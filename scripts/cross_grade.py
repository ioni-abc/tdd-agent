"""Grade one source of code against another source's test suites, at class and method level.

Code sources:  a run folder name (its code/<task>.py), or "solution" (task["solution_code"]).
Test sources:  a run folder name that has tests/<task>.py: tdd-own (the agent's own tests)
               or standalone-tests (the evaluation suite no agent saw).

Each test class of an agent-written suite is AgentTest_<method>, so one test class = one method.
  - a method passes if every test of its test class passes
  - a class passes if every test of its suite passes
A test that is in the suite but missing from the log (e.g. the code did not load) counts as failed.
Tests the code brings itself (ClassEval_7 of tdd-own defines AgentTest_clear_expr) are ignored:
only the tests of the suite file count.

From the project root:
    uv run python scripts/cross_grade.py baseline_2026-11-19T14-38-59 tdd-own_2026-11-19T14-38-57
    uv run python scripts/cross_grade.py solution standalone-tests_<timestamp>
Writes results/cross_grades/<code>__on__<tests>/grades/<task>.json and summary.json.

Needs the benchmark's packages (uv sync --group eval) and NLTK's data (ClassEval_52), or those
tasks fail to import and the numbers drop: check that "solution" on tdd-own's tests gives
1917/2050 tests (59/100 classes) and tdd-own's code gives 2050/2050.
"""

import argparse
import json
from collections import defaultdict

from tdd_agent import config
from tdd_agent.dataset import load_tasks
from tdd_agent.grading.grader import grade
from tdd_agent.grading.per_test import log_results, suite_tests
from tdd_agent.runs import experiment_dir, load_code, save_records

OUT_DIR = config.RESULTS_DIR / "cross_grades"


def short(name: str) -> str:
    return name.split("_20")[0]  # tdd-own_2026-11-19T14-38-57 -> tdd-own


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("code", help='run folder name, or "solution" for task["solution_code"]')
    parser.add_argument("tests", help="run folder name with a tests/ folder")
    args = parser.parse_args()

    tasks = {t["task_id"]: t for t in load_tasks()}
    suites = load_code(experiment_dir(args.tests), folder="tests")
    if not suites:
        parser.error(f"no tests/ in {experiment_dir(args.tests)}")
    if args.code == "solution":
        codes = {tid: t["solution_code"] for tid, t in tasks.items()}
    else:
        codes = load_code(experiment_dir(args.code))
        if not codes:
            parser.error(f"no code/ in {experiment_dir(args.code)}")

    task_ids = [tid for tid in tasks if tid in suites and tid in codes and suite_tests(suites[tid])]
    skipped = sorted(set(tasks) - set(task_ids), key=lambda t: int(t.split("_")[1]))

    records, per_task = [], {}
    tests_passed = tests_total = classes_passed = methods_passed = methods_total = 0
    for tid in task_ids:
        record = grade(tasks[tid], codes[tid], suites[tid])
        records.append(record)
        results = log_results(record.log) if not record.timed_out else {}
        expected = suite_tests(suites[tid])
        by_method = defaultdict(list)
        for cls, test in expected:
            by_method[cls].append(results.get((cls, test), False))
        passed = sum(results.get(k, False) for k in expected)
        m_passed = sum(all(v) for v in by_method.values())
        per_task[tid] = {"tests_passed": passed, "tests_total": len(expected),
                         "methods_passed": m_passed, "methods_total": len(by_method)}
        tests_passed += passed
        tests_total += len(expected)
        classes_passed += passed == len(expected)
        methods_passed += m_passed
        methods_total += len(by_method)

    out = OUT_DIR / f"{short(args.code)}__on__{short(args.tests)}"
    save_records(records, out / "grades")
    summary = {
        "code": args.code, "tests": args.tests,
        "classes": [classes_passed, len(task_ids)],
        "methods": [methods_passed, methods_total],
        "tests_passed": [tests_passed, tests_total],
        "tasks_skipped": skipped,  # no suite, no code, or a suite without tests
        "per_task": per_task,
    }
    (out / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")

    pct = lambda a, b: f"{a}/{b} ({a / b * 100:.1f}%)" if b else "0/0"
    print(f"{args.code} on the tests of {args.tests}")
    print(f"  classes: {pct(classes_passed, len(task_ids))}")
    print(f"  methods: {pct(methods_passed, methods_total)}")
    print(f"  tests:   {pct(tests_passed, tests_total)}")
    if skipped:
        print(f"  skipped ({len(skipped)}): {', '.join(skipped)}")
    print("->", out)


if __name__ == "__main__":
    main()
