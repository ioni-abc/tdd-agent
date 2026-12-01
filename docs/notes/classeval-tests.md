# How ClassEval's tests are organised

## Per method

Each method in `methods_info` has its own test class:

| `ClassEval_0` method | Test class | Tests |
| --- | --- | --- |
| `filter` | `AccessGatewayFilterTestFilter` | 8 |
| `is_start_with` | `AccessGatewayFilterTestIsStartWith` | 5 |
| `get_jwt_user` | `AccessGatewayFilterTestGetJwtUser` | 5 |
| `set_current_user_info_and_log` | `AccessGatewayFilterTest` | 1 |

Across the dataset: 410 methods, 409 with tests (`ClassEval_69.merge_pdfs` has none). Tests per method: 310 methods have exactly 5, 12 have only 1, the most is 12. 88 tasks have test classes that appear in none of the per-method copies (see "Class-level tests" below).

## Class-level tests

A **method-level test** calls one method and checks only that. A **class-level test** calls several methods in one test, usually in sequence on the same object, to check that they work together. A class can pass every method-level test and still fail at class level, e.g. when one method leaves the fields in a state another doesn't expect. ClassEval counts a class as correct only if it passes both.

```python
# method-level: only precedence
def test_precedence_1(self):
    calculator = Calculator()
    self.assertEqual(calculator.precedence('+'), calculator.precedence('-'))

# class-level: calculate, precedence and apply_operator in one test
def test_calculator(self):
    calculator = Calculator()
    self.assertEqual(calculator.calculate('1+2'), 3)
    res1 = calculator.precedence('+')
    ...
    calculator.apply_operator(operand_stack, operator_stack)
```

**Where they are:** in the same `task["test"]` field as everything else; there is no separate field. `task["test"]` for `ClassEval_16` holds four test classes: `CalculatorTestCalculate` (8 tests), `CalculatorTestPrecedence` (5), `CalculatorTestApplyOperator` (5) and the class-level `CalculatorTest` (1).

| | Stored | Used by |
| --- | --- | --- |
| Method tests | in `task["test"]` **and** copied in `methods_info[i]["test_code"]` | the TDD agent (via the copies) and the grader |
| Class-level tests | in `task["test"]` only | the grader only |

**Why not in `methods_info`:** that list has one entry per method (description, reference code, its own tests). A class-level test belongs to no single method, so there is no entry to put it under. To spot them: a name in `task["test_classes"]` that is no method's `"test_class"`.

**What the TDD agent gets:** the whole skeleton (`task["skeleton"]`), each round the method's name and its `test_code`. Not `method_description` (the same signature and docstring are already in the skeleton), and never the class-level tests.

## Tests the TDD agent never sees (measured 2026-11-13)

A test is "unseen" here when it is in `task["test"]` but in none of the per-method copies.

- **107 of 2,196 tests (4.9%)** are unseen; the agent sees the other 95%.
- 88 tasks have unseen tests, 12 have none.

| Unseen tests in the task | Tasks |
| --- | --- |
| 0 | 12 |
| 1 | 77 |
| 2 | 7 |
| 3 or more | 4 (`ClassEval_7`: 3, `ClassEval_82`: 3, `ClassEval_57`: 4, `ClassEval_49`: 6) |

The 12 with none: `ClassEval_0`, `14`, `34`, `35`, `53`, `60`, `62`, `63`, `71`, `83`, `89`, `97`. Either the task has no class-level test class, or it is filed under a method (as in `ClassEval_0`), so the agent receives it. For these 12 the agent is graded only on tests it saw.

**`ClassEval_49`:** in the full TDD run it scored 30/36 with 6 errored, exactly its 6 unseen tests. One unseen class, `JobMarketplaceTestMatchesRequirements`, covers a method that `methods_info` doesn't list, so the agent never got tests for it. It passed everything it saw and failed everything it didn't.

## Where the data departs from the paper

Section 3.2.3 of the ClassEval paper states the test-construction rules. The released data (commit `eaeac44`) doesn't fully follow them, and the paper doesn't mention the exceptions (its threats to validity cover data leakage and benchmark size).

| Paper's rule | In the data |
| --- | --- |
| "at least five test cases" for each method | 12 methods have only 1 test; `ClassEval_69.merge_pdfs` has none |
| class-level tests "with different combinations of methods under test, ensuring that each method is invoked at least once in the class-level tests" | 12 tasks have no separate class-level test class |
| (implied) tests map cleanly to methods | the class-level test class is filed under a method in some tasks (`ClassEval_0`); in `ClassEval_49` a test class covers a method missing from `methods_info` |

Together with the five broken tasks (ADR 005), this is evidence that the benchmark is hand-made and has rough edges that only show when it is run and inspected.

## Things to know when building test files

- **No imports in the per-method copies.** `methods_info[i]["test_code"]` starts directly with `class ...`; only `task["test"]` begins with `import unittest` (and other imports). Any test file built from the per-method copies needs that header on top, or it fails with `NameError: unittest`.
- **`setUp` / `tearDown`:** 82 method test classes have them.
- **Two copies of every test:** each test exists in `task["test"]` and in its method's `test_code`. Fixes must change both (decision 005).
- **Order:** `methods_info` order is not dependency order. In `ClassEval_0`, `filter` comes first but calls the other three. `dependencies["method_dependencies"]` gives the order to implement them in.

## The other fields

| Field | What it is | Used for |
| --- | --- | --- |
| `methods_info[i]["test_code"]` | that method's test class | the per-method feed for the TDD agent |
| `methods_info[i]["test_class"]` | its test class name | telling method tests from class-level tests |
| `methods_info[i]["dependencies"]` | `method_`, `field_`, `lib_dependencies` | method order; DEP(M)/DEP(F) analysis |
| `methods_info[i]["method_description"]` | one method's signature + docstring | the "implement this method" prompt |
| `methods_info[i]["solution_code"]` | reference code for one method | debugging and test audits, never agents |
| `test_classes` | all test class names | finding the class-level ones |
| `import_statement`, `class_constructor`, `class_description` | pieces of the skeleton | building the code incrementally |
| `fields` | the `self.` fields | DEP(F) analysis |

