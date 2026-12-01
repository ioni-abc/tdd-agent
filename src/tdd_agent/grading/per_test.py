"""Per-test results: which tests a suite contains, and which of them passed in a unittest log."""

import ast
import re

# "test_x (temp_file.TestClass.test_x) ... ok" -> test, class, rest of the line
HEADER = re.compile(r"^(\S+) \(.*?(\w+)\.(\w+)\) \.\.\. ?(.*)$")
STATUS = ("ok", "FAIL", "ERROR")


def suite_tests(suite: str) -> list[tuple[str, str]]:
    """(test class, test) for every test method of every class in a test file, in file order."""
    out = []
    for node in ast.parse(suite).body:
        if isinstance(node, ast.ClassDef):
            out += [(node.name, n.name) for n in node.body
                    if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name.startswith("test")]
    return out


def log_results(log: str) -> dict[tuple[str, str], bool]:
    """(test class, test) -> True if it passed. A warning printed between a test's header and
    its status pushes the status to a later line of its own, so that case is followed up."""
    out, open_test = {}, None
    for line in log.splitlines():
        m = HEADER.match(line)
        if m:
            open_test, rest = (m.group(2), m.group(1)), m.group(4).strip()
            if rest in STATUS:
                out[open_test], open_test = rest == "ok", None
        elif open_test and line.strip() in STATUS:
            out[open_test], open_test = line.strip() == "ok", None
    return out
