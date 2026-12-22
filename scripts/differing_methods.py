"""Write one Markdown file per source of truth with every method on which the non-TDD agent
and the TDD agent differ: the method's skeleton, the tests that decide it, and the code of
the non-TDD agent and of the TDD agent (first and last version).

  results/analysis/differing_methods_independent.md   independent tests (report Section 5.1)
  results/analysis/differing_methods_classeval.md     ClassEval's tests (report Section 5.2)

From the project root:
    uv run python scripts/differing_methods.py
"""

import ast
import csv
import difflib
import json
import re
from collections import Counter, defaultdict

from tdd_agent import config
from tdd_agent.grading.per_test import log_results, suite_tests

A, B = "baseline_2026-11-19T14-38-59", "tdd-own_2026-11-19T14-38-57"
EXP = config.RESULTS_DIR / "experiments"
STANDALONE = EXP / "standalone-tests_2026-12-01T15-31-55" / "tests"
OUT = config.RESULTS_DIR / "analysis"
NAME = {A: "Non-TDD agent", B: "TDD agent"}

TASKS = {t["task_id"]: t for t in json.loads(config.FIXED_DATA_PATH.read_text())}
with open(OUT / "benchmark_labels.csv", encoding="utf-8") as f:
    LABELS = {(r["task_id"], r["test_class"], r["test"]): r for r in csv.DictReader(f)}

# Notes for the 14 methods of Section 5.1, from reading the code, the tests and the logs.
NOTES_51 = {
    ("ClassEval_0", "filter"): "The docstring never says whether `/api` paths need a login. The non-TDD agent treats both prefixes of `is_start_with` (`/api`, `/login`) as open to everyone; the TDD agent's own test and the independent test both expect an `/api` request without a token to be refused.",
    ("ClassEval_16", "apply_operator"): "The docstring's example keeps the operator that was used (`([1, -1], ['-'])`), against normal stack behaviour and against ClassEval's reference solution. The non-TDD agent pops the operator (`['+']` is left). The TDD agent's first version did the same and failed its own test, which copies the example; the fix call then reads `operator_stack[-1]` and deletes `operator_stack[0]`, which matches the example but is wrong for more than two operators.",
    ("ClassEval_33", "FidelityPromo"): "The docstring does not say how to round. The non-TDD agent rounds the discount to 2 decimals (1.83); the independent test and the TDD agent's own test expect 1.825.",
    ("ClassEval_38", "process_excel_data"): "Real bug in the non-TDD agent: it builds the output name as `f\"processed_{save_file_name}\"`, which puts the prefix in front of the whole path, so with a path that contains folders no file is written.",
    ("ClassEval_40", "calculate_calorie_intake"): "The docstring's example (BMI 21.6 is 'too thin') contradicts the BMI standard in the class (20-25 is normal). The non-TDD agent follows the example; the tests follow the standard.",
    ("ClassEval_40", "condition_judge"): "Same contradiction as `calculate_calorie_intake`: the non-TDD agent returns -1 (too thin) for BMI 21.9, the tests expect 0 (normal).",
    ("ClassEval_53", "find_longest_word"): "The docstring says 'strictly case sensitive', but its example finds `'a'` when only `'A'` and `'aM'` were added. The non-TDD agent follows the rule and returns `''`; the tests copy the example.",
    ("ClassEval_58", "sweep"): "The docstring does not say whether sweeping a 0 also reveals the neighbouring cells. The non-TDD agent does (classic Minesweeper), reveals the whole board, wins and returns `True`; the tests expect only the swept cell to be revealed and the map returned.",
    ("ClassEval_69", "extract_text_from_pdfs"): "Real bug in the non-TDD agent: it calls `PyPDF2.PdfFileReader`, removed in PyPDF2 3.0, and crashes. The TDD agent's own test helper crashed the same way; its fix call added a shim that puts the old names back.",
    ("ClassEval_69", "merge_pdfs"): "Flaw in the independent tests: their helper `_make_pdf` calls `PyPDF2.PdfFileWriter`, removed in PyPDF2 3.0. It only works with the TDD agent's code, whose shim puts the old name back.",
    ("ClassEval_99", "read_zip_file"): "The docstring says 'open file object'. The non-TDD agent returns a `zipfile.ZipFile`; the tests expect a raw open file (`closed`, `read()`, `seek()`).",
    ("ClassEval_15", "mismatch_in_text"): "The docstring does not say whether to return the position in the pattern or in the text; its example uses `currentPos=0`, where both are the same. The TDD agent returns the position in the pattern (2), the independent test expects the position in the text (4). The TDD agent's own tests all use `currentPos=0`.",
    ("ClassEval_54", "remove_icons"): "The docstring does not say whether to check that the two icons match. The TDD agent refuses to remove two different icons; the independent test expects both removed. The TDD agent's own tests only remove matching icons.",
    ("ClassEval_85", "simulate_operation"): "The docstring does not say whether to stop exactly at the target temperature. The TDD agent steps one degree at a time and overshoots (38.4 instead of 37.5); the independent test expects 37.5. The TDD agent's own test accepts any temperature at or above the target.",
}


# --- source helpers ---------------------------------------------------------

def code_block(text: str) -> str:
    """The Python code in an LLM reply: the first fenced block, or the whole reply."""
    m = re.search(r"```(?:python)?\n(.*?)```", text, re.S)
    return m.group(1) if m else text


def find_def(src: str, name: str, cls: str | None = None) -> str | None:
    """Source of function `name` (inside class `cls` if given); regex fallback if `src` does not parse."""
    try:
        tree = ast.parse(src)
        scope = [n for n in ast.walk(tree) if isinstance(n, ast.ClassDef) and n.name == cls] if cls else [tree]
        for s in scope:
            for n in ast.walk(s):
                if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name == name:
                    seg = ast.get_source_segment(src, n)
                    indent = " " * n.col_offset
                    return indent + seg if seg else None
    except SyntaxError:
        pass
    m = re.search(rf"^([ \t]*)def {re.escape(name)}\(.*?(?=^\1(?:def |@)|^\S|\Z)", src, re.S | re.M)
    return m.group(0).rstrip() if m else None


def dedent(code: str) -> str:
    lines = code.splitlines()
    pad = min((len(l) - len(l.lstrip()) for l in lines if l.strip()), default=0)
    return "\n".join(l[pad:] for l in lines)


def failures(log: str) -> dict[tuple[str, str], str]:
    """(test class, test) -> the last lines of its traceback, from a unittest log."""
    out = {}
    for block in log.split("=" * 70)[1:]:
        head = re.match(r"\s*(?:FAIL|ERROR): (\w+) \(.*?(\w+)\.\1\)", block)
        if not head:
            continue
        body = block.split("-" * 70)[1] if "-" * 70 in block else block
        lines = [l for l in body.strip().splitlines() if l.strip()]
        keep = [l for l in lines if not l.lstrip().startswith(("File \"/Users", "File \"/private"))]
        out[(head.group(2), head.group(1))] = "\n".join(keep[-8:])
    return out


# --- the TDD agent's versions of a method -----------------------------------

def tdd_versions(tid: str, method: str) -> tuple[str | None, str | None, dict]:
    """(first version, last version, step) of `method` in the TDD agent's run.
    Calls come in method order: one test-writing call, then a coding call if `coded`,
    then one call per fix attempt. Each coding or fix reply holds the whole class."""
    steps = json.loads((EXP / B / "steps" / f"{tid}.json").read_text())
    replies = [c["reply"] for c in json.loads((EXP / B / "calls" / f"{tid}.json").read_text())]
    last_code, i, first = None, 0, None
    step = next(s for s in steps if s["method"] == method)
    for s in steps:
        i += 1                                     # test-writing call
        if s["coded"]:
            last_code = code_block(replies[i]); i += 1
        if s["method"] == method:
            first = find_def(last_code, method) if last_code else None
            break
        i += s["fix_attempts"]
        if s["fix_attempts"]:
            last_code = code_block(replies[i - 1])
    final = find_def((EXP / B / "code" / f"{tid}.py").read_text(), method)
    return first, final, step


# --- the cases -------------------------------------------------------------

def standalone_cases():
    """Methods (task, test class) where exactly one agent passes all its independent tests."""
    res = {}
    for run in (A, B):
        short = run.split("_20")[0]
        for suite in STANDALONE.glob("*.py"):
            g = config.RESULTS_DIR / "cross_grades" / f"{short}__on__standalone-tests" / "grades" / f"{suite.stem}.json"
            log = json.loads(g.read_text())["log"] if g.exists() else ""
            ok = log_results(log)
            by = defaultdict(list)
            for cls, t in suite_tests(suite.read_text()):
                by[cls].append((t, ok.get((cls, t), False)))
            for cls, tests in by.items():
                res[(run, suite.stem, cls)] = (tests, failures(log))
    keys = {(t, c) for _, t, c in res}
    out = []
    for tid, cls in keys:
        pa = all(o for _, o in res[(A, tid, cls)][0])
        pb = all(o for _, o in res[(B, tid, cls)][0])
        if pa != pb:
            loser = B if pa else A
            tests, fails = res[(loser, tid, cls)]
            out.append(dict(tid=tid, test_class=cls, method=cls.removeprefix("AgentTest_"),
                            winner=A if pa else B, loser=loser,
                            failing=[(t, None, fails.get((cls, t), "")) for t, o in tests if not o]))
    return out


def classeval_cases():
    """Test classes of ClassEval where exactly one agent passes all its labelled tests."""
    res = {}
    for run in (A, B):
        for g in (EXP / run / "grades").glob("*.json"):
            log = json.loads(g.read_text())["log"]
            fails = failures(log)
            by = defaultdict(list)
            for (cls, t), ok in log_results(log).items():
                lab = LABELS.get((g.stem, cls, t))
                if lab is None or lab["label"] == "no_method_info":
                    continue
                by[cls].append((t, ok, lab))
            for cls, tests in by.items():
                res[(run, g.stem, cls)] = (tests, fails)
    out = []
    for tid, cls in {(t, c) for _, t, c in res}:
        if (A, tid, cls) not in res or (B, tid, cls) not in res:
            continue
        pa = all(o for _, o, _ in res[(A, tid, cls)][0])
        pb = all(o for _, o, _ in res[(B, tid, cls)][0])
        if pa != pb:
            loser = B if pa else A
            tests, fails = res[(loser, tid, cls)]
            failing = [(t, lab, fails.get((cls, t), "")) for t, o, lab in tests if not o]
            method = Counter(lab["method"] for _, lab, _ in failing).most_common(1)[0][0]
            out.append(dict(tid=tid, test_class=cls, method=method, winner=A if pa else B, loser=loser,
                            failing=failing))
    return out


def sort_key(c):
    return (c["winner"] != B, int(c["tid"].split("_")[1]), c["method"])


# --- Markdown --------------------------------------------------------------

def test_source(tid: str, cls: str, test: str, source: str) -> str:
    if source == "standalone":
        src = (STANDALONE / f"{tid}.py").read_text()
    elif source == "classeval":
        src = TASKS[tid]["test"]
    else:
        src = (EXP / B / "tests" / f"{tid}.py").read_text()
    return dedent(find_def(src, test, cls) or f"# {cls}.{test} not found")


def py(code: str | None, header: str) -> str:
    body = dedent(code) if code else "# (method not found in this version)"
    return f"```python\n# {header}\n{body}\n```\n"


def render(case: dict, source: str, n: int) -> str:
    tid, method = case["tid"], case["method"]
    task = TASKS[tid]
    first, final, step = tdd_versions(tid, method)
    base = find_def((EXP / A / "code" / f"{tid}.py").read_text(), method)
    skel = find_def(task["skeleton"], method)
    md = [f"## {n}. `{method}` ({tid}, class `{task['class_name']}`)\n"]
    md.append(f"- **Passes only with:** {NAME[case['winner']]}\n- **Fails with:** {NAME[case['loser']]}")
    if source == "classeval":
        md.append(f"- **ClassEval test class:** `{case['test_class']}`")
        labs = Counter(lab["label"] for _, lab, _ in case["failing"])
        md.append("- **Labels of the failing tests:** " + ", ".join(f"{k} ({v})" for k, v in sorted(labs.items())))
    md.append(f"- **TDD agent's step for this method:** {step['red_passed']}/{step['tests_in_suite']} tests passed before coding, "
              f"coded: {step['coded']}, fix calls: {step['fix_attempts']}, green: {step['green']}\n")
    note = NOTES_51.get((tid, method)) if source == "standalone" else None
    md.append(f"**What happens:** {note}\n" if note else "**What happens:** [TBD: to be investigated]\n")

    md.append("### Skeleton (what both agents were given)\n")
    md.append(py(skel, f"{task['class_name']}.{method}, from the task's skeleton"))

    md.append(f"### Failing tests of the {NAME[case['loser']]}\n")
    for test, lab, err in case["failing"]:
        cls = case["test_class"]
        src = test_source(tid, cls, test, source)
        md.append(f"**`{test}`**" + (f" — label: *{lab['label']}*" if lab else ""))
        if lab and lab.get("reason"):
            md.append(f"\n> Label reason: {lab['reason']}\n")
        md.append(f"\n```python\n{src}\n```\n")
        if err:
            md.append(f"Error:\n\n```text\n{err}\n```\n")

    md.append("### Non-TDD agent's code\n")
    md.append(py(base, f"Non-TDD agent ({'passes' if case['winner'] == A else 'fails'})"))
    md.append("### TDD agent's code\n")
    if first and final and dedent(first).strip() == dedent(final).strip():
        md.append(py(final, f"TDD agent, first and last version are the same ({'passes' if case['winner'] == B else 'fails'})"))
    else:
        md.append(py(first, "TDD agent, first version (written before any fix call for this method)"))
        md.append(py(final, f"TDD agent, last version ({'passes' if case['winner'] == B else 'fails'})"))
        if first and final:
            diff = difflib.unified_diff(dedent(first).splitlines(), dedent(final).splitlines(),
                                        "first version", "last version", lineterm="")
            md.append("What changed between the two versions:\n\n```diff\n" + "\n".join(diff) + "\n```\n")
    own = (EXP / B / "tests" / f"{tid}.py").read_text()
    own_cls = f"AgentTest_{method}"
    own_tests = [t for c, t in suite_tests(own) if c == own_cls]
    if own_tests:
        md.append("### TDD agent's own tests for this method\n")
        md.append("```python\n" + "\n\n".join(test_source(tid, own_cls, t, "own") for t in own_tests) + "\n```\n")
    return "\n".join(md) + "\n---\n"


def write(cases, source: str, path, title: str, intro: str) -> None:
    cases = sorted(cases, key=sort_key)
    wins = Counter(NAME[c["winner"]] for c in cases)
    md = [f"# {title}\n", intro + "\n",
          f"{len(cases)} cases: {wins[NAME[B]]} pass only with the TDD agent, {wins[NAME[A]]} only with the non-TDD agent.\n",
          "Runs: non-TDD agent `" + A + "`, TDD agent `" + B + "`. Generated by `scripts/differing_methods.py`.\n",
          "| # | Method | Task | Passes only with |\n|---|---|---|---|"]
    md += [f"| {i} | `{c['method']}` | {c['tid']} | {NAME[c['winner']]} |" for i, c in enumerate(cases, 1)]
    md.append("\n---\n")
    md += [render(c, source, i) for i, c in enumerate(cases, 1)]
    path.write_text("\n".join(md), encoding="utf-8")
    print(f"{path}: {len(cases)} cases")


def main() -> None:
    write(standalone_cases(), "standalone", OUT / "differing_methods_independent.md",
          "Methods on which the two agents differ: independent tests (report Section 5.1)",
          "Each case is a method that passes all its independent tests with one agent and fails at least one with the other.")
    write(classeval_cases(), "classeval", OUT / "differing_methods_classeval.md",
          "Methods on which the two agents differ: ClassEval's tests (report Section 5.2)",
          "Each case is a ClassEval test class (normally one method) whose labelled tests all pass with one agent "
          "and not with the other. Labels and reasons come from `results/analysis/benchmark_labels.csv`.")


if __name__ == "__main__":
    main()
