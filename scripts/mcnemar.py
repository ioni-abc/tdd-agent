"""Paired comparison of two runs, method by method: exact McNemar test.

A method passes if every test of its test class passes. Only methods where the two runs
differ count: b = passes only in run A, c = passes only in run B. Under "no difference",
b ~ Binomial(b + c, 0.5); the p-value is the exact two-sided binomial probability.

Truths:
  standalone   results/cross_grades/<run>__on__standalone-tests/grades/*.json (suite tests only)
  bm, stated   each run's grades/*.json, joined with results/analysis/benchmark_labels.csv
               (stated: only tests labelled stated; methods without one are left out;
                no_method_info tests belong to no method and are left out)

From the project root:
    uv run python scripts/mcnemar.py
"""

import csv
import json
from collections import defaultdict
from math import comb

from tdd_agent import config
from tdd_agent.grading.per_test import log_results, suite_tests

A, B = "baseline_2026-11-19T14-38-59", "tdd-own_2026-11-19T14-38-57"
EXP = config.RESULTS_DIR / "experiments"
STANDALONE = EXP / "standalone-tests_2026-12-01T15-31-55" / "tests"


def exact_p(b: int, c: int) -> float:
    n, k = b + c, min(b, c)
    if n == 0:
        return 1.0
    return min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n)


def methods_standalone(run: str) -> dict:
    short = run.split("_20")[0]
    out = {}
    for suite_file in STANDALONE.glob("*.py"):
        tid = suite_file.stem
        g = config.RESULTS_DIR / "cross_grades" / f"{short}__on__standalone-tests" / "grades" / f"{tid}.json"
        res = log_results(json.loads(g.read_text())["log"]) if g.exists() else {}
        by = defaultdict(list)
        for cls, test in suite_tests(suite_file.read_text()):
            by[cls].append(res.get((cls, test), False))
        for cls, oks in by.items():
            out[(tid, cls)] = all(oks)
    return out


def labels() -> dict:
    with open(config.RESULTS_DIR / "analysis" / "benchmark_labels.csv", encoding="utf-8") as f:
        return {(r["task_id"], r["test_class"], r["test"]): r["label"] for r in csv.DictReader(f)}


def methods_bm(run: str, lab: dict, stated_only: bool) -> dict:
    by = defaultdict(list)
    for g in (EXP / run / "grades").glob("*.json"):
        tid = g.stem
        res = log_results(json.loads(g.read_text())["log"])
        for (cls, test), ok in res.items():
            label = lab.get((tid, cls, test))
            if label is None or label == "no_method_info":
                continue
            if stated_only and label != "stated":
                continue
            by[(tid, cls)].append(ok)
    return {m: all(v) for m, v in by.items()}


def compare(name: str, a: dict, b: dict) -> None:
    keys = sorted(set(a) & set(b))
    only_a = sum(a[k] and not b[k] for k in keys)
    only_b = sum(b[k] and not a[k] for k in keys)
    print(f"{name:12s} methods={len(keys)}  A={sum(a[k] for k in keys)}  B={sum(b[k] for k in keys)}  "
          f"only A={only_a}  only B={only_b}  p={exact_p(only_a, only_b):.3f}")


def main() -> None:
    print(f"A = {A}\nB = {B}")
    compare("standalone", methods_standalone(A), methods_standalone(B))
    lab = labels()
    compare("bm all", methods_bm(A, lab, False), methods_bm(B, lab, False))
    compare("bm stated", methods_bm(A, lab, True), methods_bm(B, lab, True))


if __name__ == "__main__":
    main()
