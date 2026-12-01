"""The standalone-tests suite: tests written from the docstrings, shown to no agent.

Writes tests exactly as the own-tests agent (TDDOwnTestsAgent) does, with the same prompt
(TEST_WRITER_SYSTEM, TDD_WRITE_TESTS), the same skeleton, the same method order, 5 tests per
method and the same checks, but writes no code. Each run is one sample (ADR 014), so this
suite differs from the own-tests agent's tests while being made the same way. It is used only
to grade agents' code (scripts/cross_grade.py).

From the project root:
    uv run python scripts/generate.py standalone-tests
Saves tests/<task_id>.py (the suite), calls/ and steps/; code/<task_id>.py is left empty.
"""

from tdd_agent.agents.interface import AgentResult
from tdd_agent.agents.tdd_own_tests import TDDOwnTestsAgent
from tdd_agent.dataset import clean_skeleton, methods_in_order


class StandaloneTestsWriter(TDDOwnTestsAgent):
    name = "standalone-tests"

    def generate(self, task: dict) -> AgentResult:
        skeleton = clean_skeleton(task)
        suite = self._suite_header(task)
        calls, steps = [], []
        for method in methods_in_order(task):
            tests, written = self._write_tests(task, method, skeleton, suite, calls, self.tests_per_method)
            if tests.strip():
                suite += "\n\n" + tests
            steps.append({"method": method["method_name"], "tests_written": written, "tests_valid": bool(tests)})
        return AgentResult(task_id=task["task_id"], code="", calls=calls, steps=steps, tests=suite)
