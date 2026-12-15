"""Count LLM calls, tokens and time per run, from each run's calls/<task>.json.

Every call record holds model, stop_reason, input_tokens, output_tokens and seconds.
Per run it reports totals, the mean per task (class), and calls cut off at max_tokens.

From the project root:
    uv run python scripts/count_tokens.py
    uv run python scripts/count_tokens.py --runs baseline_2026-11-19T14-38-59,tdd-own_2026-11-19T14-38-57
Writes results/analysis/token_usage.csv.
"""

import argparse
import csv
import json

from tdd_agent import config

RUNS = [
    "baseline_2026-11-19T14-38-59",   # #1 no TDD
    "tdd-own_2026-11-19T14-38-57",    # #3 TDD, own tests
    "tdd_2026-11-19T14-38-58",        # #2 reference, given BM's tests
    "standalone-tests_2026-12-01T15-31-55",  # evaluation suite (tests only, no code)
]
OUT = config.RESULTS_DIR / "analysis" / "token_usage.csv"


def count(run: str) -> dict:
    files = sorted((config.RESULTS_DIR / "experiments" / run / "calls").glob("*.json"))
    calls = [c for f in files for c in json.loads(f.read_text(encoding="utf-8"))]
    tasks = len(files)
    # test-writing calls: the reply is a unittest class named AgentTest_<method> (heuristic, by reply text)
    tw = [c for c in calls if "class AgentTest_" in c["reply"] and "unittest.TestCase" in c["reply"]]
    inp = sum(c["input_tokens"] for c in calls)
    out = sum(c["output_tokens"] for c in calls)
    return {
        "run": run,
        "tasks": tasks,
        "calls": len(calls),
        "input_tokens": inp,
        "output_tokens": out,
        "total_tokens": inp + out,
        "seconds": round(sum(c.get("seconds", 0) for c in calls), 1),
        "calls_per_task": round(len(calls) / tasks, 1),
        "tokens_per_task": round((inp + out) / tasks),
        "test_writing_calls": len(tw),
        "test_writing_tokens": sum(c["input_tokens"] + c["output_tokens"] for c in tw),
        "cut_off_at_max_tokens": sum(c.get("stop_reason") == "max_tokens" for c in calls),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--runs", help="comma-separated run folder names (default: baseline, tdd-own, tdd, standalone-tests)")
    args = parser.parse_args()
    rows = [count(r) for r in (args.runs.split(",") if args.runs else RUNS)]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    for r in rows:
        print(r)
    print("->", OUT)


if __name__ == "__main__":
    main()
