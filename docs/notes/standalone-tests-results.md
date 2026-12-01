# TDD vs no TDD under three truths, and why the result flips (1 Dec 2026)

Design agreed with the professor on 1 Dec: the main comparison is #1 `no-tests-agent` (no TDD) against #3 `own-tests-agent` (TDD with its own tests). #2 `bm-tests-agent` goes to a side chapter. Both class-level and method-level pass rates are reported.

- Runs: `baseline_2026-11-19T14-38-59` (#1), `tdd-own_2026-11-19T14-38-57` (#3), `tdd_2026-11-19T14-38-58` (#2). One sampled run each, `claude-haiku-5-5`.
- New suite: `standalone-tests_2026-12-01T15-31-55`, written by `src/tdd_agent/agents/standalone_tests.py` exactly like #3's tests (same prompt `TDD_WRITE_TESTS`, same skeleton, same method order, 5 tests per method, same checks), shown to no agent. 2050 tests, 410 methods.
- Grading: `scripts/cross_grade.py <code> <tests>`; results in `results/cross_grades/<code>__on__<tests>/`. A method passes if every test of its `AgentTest_<method>` class passes. Branch `standalone-tests`.

## Results

### Truth 1: the benchmark's tests (`task["test"]`)
| | #1 no TDD | #3 TDD | #2 (side) |
| --- | --- | --- | --- |
| Classes, all tests | 51/100 | 43/100 | 97/100 |
| Methods, all tests | 332/409 (81.2%) | 318/409 (77.8%) | 405/409 (99.0%) |
| Classes, `stated` tests | 86/99 | 84/99 | 98/99 |
| Methods, `stated` tests | 357/376 (94.9%) | 355/376 (94.4%) | 372/376 (98.9%) |

### Truth 2: #3's own tests (biased: #3's code was written to pass them)
| Code | Classes | Methods | Tests |
| --- | --- | --- | --- |
| #1 no TDD | 89/100 | 397/410 (96.8%) | 2021 (98.6%) |
| #3 TDD | 100/100 | 410/410 (100%) | 2050 (100%) |
| #2 (side) | 70/100 | 366/410 (89.3%) | 1919 (93.6%) |
| `task["solution_code"]` | 59/100 | 352/410 (85.9%) | 1917 (93.5%) |

### Truth 3: `standalone-tests` (seen by no agent; the fair comparison)
| Code | Classes | Methods | Tests |
| --- | --- | --- | --- |
| #1 no TDD | 82/100 | 388/410 (94.6%) | 2008 (98.0%) |
| #3 TDD | **88/100** | **396/410 (96.6%)** | **2032 (99.1%)** |
| #2 (side) | 69/100 | 362/410 (88.3%) | 1921 (93.7%) |
| `task["solution_code"]` | 55/100 | 337/410 (82.2%) | 1885 (92.0%) |

- The result flips: on the benchmark's tests #1 leads (51 vs 43 classes; tied on `stated` tests), on tests written from the docstrings #3 leads (88 vs 82 classes).
- #2 drops to about 70/100 on docstring-derived tests: fitting the benchmark's tests pulls its code away from the docstrings (side-chapter finding).
- The benchmark's own solution passes only 55/100 classes of tests written from its docstrings.
- Environment: grading needs `uv sync --group eval` and NLTK data; a slow machine can hit the 5 s timeout on ClassEval_44 and ClassEval_52. Numbers above are from Ivan's Mac.

## Why #3 leads on `standalone-tests`: the 12 classes where the agents differ

Read by hand (by the assistant; not double-checked). 9 classes pass only for #3, 3 only for #1.

### #3 passes, #1 fails
| Class | Failing tests of #1 | Cause | Kind |
| --- | --- | --- | --- |
| ClassEval_16 | 1 | `apply_operator` fails the docstring's own example | real bug in #1 |
| ClassEval_58 | 1 | `sweep` returns a bool while the game continues; the docstring says it returns the player map | real bug in #1 |
| ClassEval_69 | 10 | `merge_pdfs` uses `PdfFileWriter`, removed in PyPDF2 3.0 (the benchmark's solution does the same) | real bug in #1 (library version) |
| ClassEval_38 | 5 | `process_excel_data` writes to `"processed_" + path`, which fails for a path with folders, so `write_excel` returns 0 | real bug in #1, though the output name is not specified |
| ClassEval_0 | 1 | does an `/api` request without a token pass `filter`? The docstring does not say | shared guess |
| ClassEval_33 | 1 | `FidelityPromo` rounds to 2 decimals; rounding is not stated | shared guess |
| ClassEval_99 | 3 | `read_zip_file` returns a `zipfile.ZipFile`; the tests read "open file object" as a raw file | shared guess |
| ClassEval_40 | 2 | the docstring's example (-1 for BMI 21.6) contradicts the stated male range 20-25; #1 followed the example, the tests follow the range | contradictory docstring |
| ClassEval_53 | 1 | the docstring's example contradicts "strictly case sensitive"; the test copies the example | contradictory docstring |

### #1 passes, #3 fails
| Class | Failing tests of #3 | Cause | Kind |
| --- | --- | --- | --- |
| ClassEval_15 | 1 | `mismatch_in_text` returns the offset in the pattern; the test expects the position in the text (the docstring's example starts at 0, so it can't tell them apart) | guess, differs from the test |
| ClassEval_54 | 1 | `remove_icons` does not clear two different icons; whether it checks they match is not stated | guess, differs from the test |
| ClassEval_85 | 2 | `simulate_operation` overshoots the target (38.4 for 37.5); the docstring's example (18 steps) agrees with #3, the test expects it to stop exactly at the target | guess, differs from the test |

### Reading
- 4 of #3's 9 extra classes are real bugs in #1 (16, 58, 69, 38). TDD caught them because #3 ran its code: the docstring example in 16, the return value in 58, and the removed PyPDF2 API in 69 all fail when executed. #1 never runs its code.
- 3 are shared guesses (0, 33, 99) and 2 are contradictory docstrings (40, 53): there #3 and the test writer read the docstring the same way. This is the same-procedure bias.
- #1's 3 extra classes are all guesses where #3 guessed differently from the test writer; none is a clear bug in #3.
- So part of the lead is genuine (about 4 classes) and part is shared interpretation (about 5 classes, offset by 3 the other way).

## Threats to validity
- `standalone-tests` were written by the same model and procedure as #3's tests, so where a docstring is silent they share #3's guesses.
- #3 differs from #1 in two ways at once: it writes tests first, and it runs its code and fixes it. The bugs above were caught by running the code, so the benefit may come from execution feedback rather than from writing tests first.
- One sampled run per agent; 100 tasks; the gaps are 6 classes, 8 methods and 24 tests.
- The classification of the 12 classes is one reading by the assistant.
