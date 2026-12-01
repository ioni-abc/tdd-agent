# Docs

**Start here if you are taking over:** [HANDOFF.md](HANDOFF.md), the whole project from the start to 27 Nov 2026.

Two kinds of documents live here, both in Markdown and versioned with the code.

| Folder | What goes in it | Written when |
| --- | --- | --- |
| `notes/` | Learning notes: something I didn't know and now understand. Question, answer, small example. | Right after the question comes up |
| `decisions/` | Architecture Decision Records (ADRs): a design choice, why it was made, and what follows from it. | When a decision is made, or when it changes |

Notes are for me. Decisions feed the design chapter of the thesis.

| Note | Covers |
| --- | --- |
| [python.md](notes/python.md) | paths, imports, lambda, temp files, subprocess |
| [tooling.md](notes/tooling.md) | uv (incl. dependency groups and conflicts), Ruff, venvs, VS Code, macOS, git and GitHub |
| [evaluation.md](notes/evaluation.md) | decoding, pass@k, ClassEval strategies, TGen |
| [parsing-unittest-logs.md](notes/parsing-unittest-logs.md) | `parse_log` line by line, regex reference |
| [grader.md](notes/grader.md) | `grade()` and `GradeRecord`, Pydantic basics, review notes |
| [reference-run.md](notes/reference-run.md) | the reference run: results, reading the output, the script's refactor |
| [timeout.md](notes/timeout.md) | the runner's timeout, `RunOutput`, `TimeoutExpired` |
| [classeval-tests.md](notes/classeval-tests.md) | how ClassEval's tests are organised; class-level tests; which tests the agent never sees; where the data departs from the paper |
| [benchmark-fixes.md](notes/benchmark-fixes.md) | how the five broken tasks were diagnosed and fixed; flaky tests; fixes as data |
| [saving-results.md](notes/saving-results.md) | `runs.py` part by part, reference vs experiment layout, the checkpoint |
| [agents-and-llm.md](notes/agents-and-llm.md) | dependency injection, `Protocol`, the baseline agent, the temperature removal, today's bugs |
| [baseline-results.md](notes/baseline-results.md) | the first full baseline run: 48/100, near misses, crashes, cost |
| [tdd-agent.md](notes/tdd-agent.md) | the TDD agent part by part, its step log, how it was tested |
| [project-timeline.md](notes/project-timeline.md) | every step so far, oldest first, and the results each produced |
| [results-of-insception-run-for-inconsistencies.md](notes/results-of-insception-run-for-inconsistencies.md) | the per-test docstring check: labels, results on all 100 tasks, the wrong-method defect, the readable task export |
| [runs-on-fixed-benchmark.md](notes/runs-on-fixed-benchmark.md) | baseline (51/100) and TDD agent v1 (97/100) on the fixed benchmark, and why v1 fails three classes |
| [tdd-own-results.md](notes/tdd-own-results.md) | the agent that writes its own tests: three evaluations (43/100, 100/100, 59/100), the 41 classes where the BM's code fails its tests |
| [label-examples.md](notes/label-examples.md) | the labels `no_method_info` and `other_inconsistency`, each with a real example from ClassEval_1 |
| [cross-check-results-and-where-we-stand.md](notes/cross-check-results-and-where-we-stand.md) | pass rate per test label for the three agents, what it supports, and the open concern about the thesis's contribution |
| [standalone-tests-results.md](notes/standalone-tests-results.md) | #1 vs #3 under three truths (benchmark's tests, #3's tests, standalone-tests); why TDD leads on standalone-tests |

## Decision records

- One file per decision: `NNN-short-title.md`, numbered in order and never renumbered.
- Each has a **Status**: `Proposed` (suggested, not yet confirmed), `Accepted`, or `Superseded by NNN`.
- A decision that changes is not edited away: mark it `Superseded` and write a new record.

| # | Decision | Status |
| --- | --- | --- |
| [001](decisions/001-project-layout.md) | One uv package, one module per job | Accepted |
| [002](decisions/002-grader-takes-code.md) | The grader takes code, not a source label | Accepted |
| [003](decisions/003-design-patterns.md) | Design patterns used, and those avoided | Accepted |
| [004](decisions/004-incremental-development.md) | Build module by module, simplest version first | Accepted |
| [005](decisions/005-classeval-data-and-test-fixes.md) | Pin ClassEval data; fix broken tests (or reference solutions) in a separate, logged copy: 5 fixed, 100/100 | Accepted |
| [006](decisions/006-known-broken-tasks.md) | Exclude known-broken tasks from main results | Superseded by 005's fixes: nothing excluded |
| [007](decisions/007-python-environments.md) | One environment, Python 3.12 (verified against the 3.8 results) | Accepted |
| [008](decisions/008-evaluation-metric.md) | Greedy class-level pass@1 as the main metric | Superseded by 014 |
| [009](decisions/009-pydantic-models-for-records.md) | Pydantic models for results that cross a boundary | Accepted |
| [010](decisions/010-eval-dependency-group.md) | ClassEval's test packages in an `eval` group, pinned (`numpy<2`, `pandas<3`) | Accepted |
| [011](decisions/011-tdd-agent-v1-sees-all-tests.md) | TDD agent v1 receives all of ClassEval's tests, method by method | Accepted |
| [012](decisions/012-tdd-agent-loop.md) | The TDD agent's red/green loop | Accepted (implemented) |
| [013](decisions/013-results-storage.md) | Results storage in `runs.py`; reference and reported experiment results committed to git | Accepted |
| [014](decisions/014-sampled-decoding.md) | Sampled decoding at the API's fixed temperature; samples per task as a parameter | Accepted |
| [015](decisions/015-llm-wrapper-and-agent-interface.md) | An LLM wrapper injected into agents; one agent interface; shared prompts | Accepted |

## Commit messages

Commits that only touch `docs/` use a prefix, so they stand apart from code commits in the history:

- `docs(notes): …` for learning notes
- `docs(adr): …` for decision records
- `docs: …` for anything else in `docs/`

Code commits keep the `Add: …` style.

## Plan

The step-by-step to-do list for the 13 Nov meeting: [Thesis to-do: TDD agent for the 13 Nov meeting](https://claude.ai/artifact/Uda2wxkCkqknWKkY1HiN7n).
