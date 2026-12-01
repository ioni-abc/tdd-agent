import unittest


import unittest

class AgentTest_count(unittest.TestCase):

    def test_count_1(self):
        # Docstring example: C(4, 2) = 6
        self.assertEqual(CombinationCalculator.count(4, 2), 6)

    def test_count_2(self):
        # C(5, 2) = 10
        self.assertEqual(CombinationCalculator.count(5, 2), 10)

    def test_count_3(self):
        # C(6, 3) = 20
        self.assertEqual(CombinationCalculator.count(6, 3), 20)

    def test_count_4(self):
        # Choosing zero elements, or all elements, gives exactly one combination
        self.assertEqual(CombinationCalculator.count(7, 0), 1)
        self.assertEqual(CombinationCalculator.count(4, 4), 1)

    def test_count_5(self):
        # C(10, 5) = 252; result must be an int
        result = CombinationCalculator.count(10, 5)
        self.assertEqual(result, 252)
        self.assertIsInstance(result, int)

import unittest

class AgentTest_count_all(unittest.TestCase):

    def test_count_all_1(self):
        # Docstring example: count_all(4) = 15
        self.assertEqual(CombinationCalculator.count_all(4), 15)

    def test_count_all_2(self):
        # Sum of C(n, k) for k = 1..n: n=1 -> 1, n=2 -> 3, n=3 -> 7; result must be an int
        for n, expected in [(1, 1), (2, 3), (3, 7)]:
            with self.subTest(n=n):
                result = CombinationCalculator.count_all(n)
                self.assertEqual(result, expected)
                self.assertIsInstance(result, int)

    def test_count_all_3(self):
        # Larger small-n values: n=5 -> 31, n=10 -> 1023
        self.assertEqual(CombinationCalculator.count_all(5), 31)
        self.assertEqual(CombinationCalculator.count_all(10), 1023)

    def test_count_all_4(self):
        # Boundary: 2^63-1 is not greater than 2^63-1, so the exact int must be returned
        # count_all(63) = 2^63 - 1
        result = CombinationCalculator.count_all(63)
        self.assertEqual(result, 2 ** 63 - 1)
        self.assertIsInstance(result, int)

    def test_count_all_5(self):
        # Overflow: count_all(64) = 2^64 - 1 is greater than 2^63-1, so float("inf") is returned
        result = CombinationCalculator.count_all(64)
        self.assertEqual(result, float("inf"))
        self.assertIsInstance(result, float)
        self.assertEqual(CombinationCalculator.count_all(100), float("inf"))

import math

import unittest

class AgentTest_select(unittest.TestCase):

    def test_select_1(self):
        # Docstring example: select(2) on ["A", "B", "C", "D"]
        calc = CombinationCalculator(["A", "B", "C", "D"])
        self.assertEqual(
            calc.select(2),
            [['A', 'B'], ['A', 'C'], ['A', 'D'], ['B', 'C'], ['B', 'D'], ['C', 'D']]
        )

    def test_select_2(self):
        # Number of combinations returned must equal C(n, m)
        data = ["A", "B", "C", "D", "E"]
        calc = CombinationCalculator(data)
        for m in (1, 2, 3, 4, 5):
            with self.subTest(m=m):
                result = calc.select(m)
                self.assertEqual(len(result), math.comb(len(data), m))

    def test_select_3(self):
        # Selecting all elements yields exactly one combination equal to the full data list
        data = ["A", "B", "C", "D"]
        calc = CombinationCalculator(data)
        self.assertEqual(calc.select(len(data)), [['A', 'B', 'C', 'D']])

    def test_select_4(self):
        # Each combination has exactly m elements, all taken from the data, with no repeats
        data = ["A", "B", "C", "D", "E"]
        calc = CombinationCalculator(data)
        m = 3
        result = calc.select(m)
        self.assertIsInstance(result, list)
        for combination in result:
            with self.subTest(combination=combination):
                self.assertIsInstance(combination, list)
                self.assertEqual(len(combination), m)
                self.assertEqual(len(set(combination)), m)
                for item in combination:
                    self.assertIn(item, data)

    def test_select_5(self):
        # Elements inside each combination keep the order of the original data list,
        # and combinations are generated in that same index order
        calc = CombinationCalculator(["C", "A", "B"])
        self.assertEqual(
            calc.select(2),
            [['C', 'A'], ['C', 'B'], ['A', 'B']]
        )

import math

import unittest

class AgentTest_select_all(unittest.TestCase):

    def test_select_all_1(self):
        # Docstring example: select_all on ["A", "B", "C", "D"]
        calc = CombinationCalculator(["A", "B", "C", "D"])
        self.assertEqual(
            calc.select_all(),
            [['A'], ['B'], ['C'], ['D'],
             ['A', 'B'], ['A', 'C'], ['A', 'D'], ['B', 'C'], ['B', 'D'], ['C', 'D'],
             ['A', 'B', 'C'], ['A', 'B', 'D'], ['A', 'C', 'D'], ['B', 'C', 'D'],
             ['A', 'B', 'C', 'D']]
        )

    def test_select_all_2(self):
        # Total number of combinations equals sum of C(n, k) for k = 1..n, i.e. 2^n - 1
        for data in (["A"], ["A", "B"], ["A", "B", "C"], ["A", "B", "C", "D", "E"]):
            with self.subTest(n=len(data)):
                n = len(data)
                expected = sum(math.comb(n, k) for k in range(1, n + 1))
                self.assertEqual(expected, 2 ** n - 1)
                self.assertEqual(len(CombinationCalculator(data).select_all()), expected)

    def test_select_all_3(self):
        # Every combination is a list of 1..n distinct elements taken from the data,
        # and no combination appears twice
        data = ["A", "B", "C", "D", "E"]
        calc = CombinationCalculator(data)
        result = calc.select_all()
        self.assertIsInstance(result, list)
        seen = set()
        for combination in result:
            with self.subTest(combination=combination):
                self.assertIsInstance(combination, list)
                self.assertGreaterEqual(len(combination), 1)
                self.assertLessEqual(len(combination), len(data))
                self.assertEqual(len(set(combination)), len(combination))
                for item in combination:
                    self.assertIn(item, data)
                key = tuple(combination)
                self.assertNotIn(key, seen)
                seen.add(key)

    def test_select_all_4(self):
        # A single-element data list yields exactly one combination containing that element
        calc = CombinationCalculator(["X"])
        self.assertEqual(calc.select_all(), [['X']])

    def test_select_all_5(self):
        # select_all uses select: its result is the concatenation of select(1), select(2), ...
        # select(n) in order, so combinations are grouped by size in increasing order
        data = ["C", "A", "B"]
        calc = CombinationCalculator(data)
        expected = []
        for m in range(1, len(data) + 1):
            expected.extend(calc.select(m))
        self.assertEqual(calc.select_all(), expected)
        sizes = [len(c) for c in calc.select_all()]
        self.assertEqual(sizes, sorted(sizes))

import math

import unittest

class AgentTest__select(unittest.TestCase):

    def test__select_1(self):
        # Docstring example: _select(0, [None] * 2, 0, result) on ["A", "B", "C", "D"]
        calc = CombinationCalculator(["A", "B", "C", "D"])
        result = []
        calc._select(0, [None] * 2, 0, result)
        self.assertEqual(
            result,
            [['A', 'B'], ['A', 'C'], ['A', 'D'], ['B', 'C'], ['B', 'D'], ['C', 'D']]
        )

    def test__select_2(self):
        # The method returns None; its output is delivered through the result list
        calc = CombinationCalculator(["A", "B", "C", "D"])
        result = []
        returned = calc._select(0, [None] * 2, 0, result)
        self.assertIsNone(returned)
        self.assertIsInstance(result, list)

    def test__select_3(self):
        # Number of combinations produced must equal C(n, m) for each m
        data = ["A", "B", "C", "D", "E"]
        calc = CombinationCalculator(data)
        for m in (1, 2, 3, 4, 5):
            with self.subTest(m=m):
                result = []
                calc._select(0, [None] * m, 0, result)
                self.assertEqual(len(result), math.comb(len(data), m))

    def test__select_4(self):
        # Each combination has exactly len(resultList) distinct elements taken from the data,
        # with elements kept in the original data order
        data = ["A", "B", "C", "D", "E"]
        calc = CombinationCalculator(data)
        m = 3
        result = []
        calc._select(0, [None] * m, 0, result)
        for combination in result:
            with self.subTest(combination=combination):
                self.assertIsInstance(combination, list)
                self.assertEqual(len(combination), m)
                self.assertEqual(len(set(combination)), m)
                for item in combination:
                    self.assertIn(item, data)
                positions = [data.index(item) for item in combination]
                self.assertEqual(positions, sorted(positions))

    def test__select_5(self):
        # dataIndex is the index of the data where selection starts:
        # selecting 2 elements from index 1 of ["A", "B", "C", "D"] only uses "B", "C", "D"
        calc = CombinationCalculator(["A", "B", "C", "D"])
        result = []
        calc._select(1, [None] * 2, 0, result)
        self.assertEqual(
            result,
            [['B', 'C'], ['B', 'D'], ['C', 'D']]
        )