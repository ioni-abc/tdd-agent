# 011: TDD agent v1 receives all of ClassEval's tests, method by method

- **Status:** Accepted
- **Date:** 2026-11-06

## Context

- The original plan had the agent write its own tests (agent_3). The professor was not keen: ClassEval already provides tests, and an agent writing weak tests would make the TDD loop look bad for reasons unrelated to TDD. It also mixes two skills in one measurement.
- ClassEval is organised per method: 409 of 410 methods have their own test class in `methods_info[i]["test_code"]` (most have 5 tests; `ClassEval_69.merge_pdfs` has none). That is a ready-made one-method-at-a-time feed.
- Prior work (TGen) gives the model tests and grades on separate private tests. ClassEval has no separate private tests.
- Grading an agent on the tests it was given answers a weaker question: it can pass without implementing the behaviour, the score saturates near 100% with a fix loop, and a win over the baseline (which sees no tests) can be attributed to access to the tests.

## Decision

The agent receives ClassEval's tests, one method at a time, and is graded on all tests.

## Evidence since (2026-11-13)

- Full runs, one sample each: baseline 48/100, TDD agent 96/100 (3.8 calls per task; 1.51M input + 0.64M output tokens against 97k + 179k).
- The TDD agent is graded mostly on tests it saw: only 107 of 2,196 tests (4.9%) are never given to it, in 88 of the 100 tasks, between 0 and 6 per task.
- `ClassEval_49` failed exactly its 6 unseen tests (30/36), having passed everything it saw.
- ClassEval's data doesn't follow its paper's own test rules everywhere (12 tasks without a separate class-level test class).

## Consequences

- v1 results carry the weakness above, and are presented with it.
- External numbers (ClassEval's paper) are context only; the result is the controlled comparison baseline vs TDD, same model and tasks. Prior work is connected by reimplementing its approach (holistic = baseline) rather than by comparing numbers.
