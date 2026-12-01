import unittest


import unittest

class AgentTest_setNum(unittest.TestCase):

    def test_setNum_1(self):
        a = AvgPartition([1, 2, 3, 4], 2)
        self.assertEqual(a.setNum(), (2, 0))

    def test_setNum_2(self):
        a = AvgPartition([1, 2, 3, 4, 5], 2)
        self.assertEqual(a.setNum(), (2, 1))

    def test_setNum_3(self):
        a = AvgPartition([10, 20, 30, 40, 50], 3)
        self.assertEqual(a.setNum(), (1, 2))

    def test_setNum_4(self):
        a = AvgPartition([1, 2, 3], 1)
        result = a.setNum()
        self.assertIsInstance(result, tuple)
        self.assertEqual(result, (3, 0))

    def test_setNum_5(self):
        a = AvgPartition([1, 2, 3, 4, 5, 6, 7], 7)
        self.assertEqual(a.setNum(), (1, 0))

import unittest

class AgentTest_get(unittest.TestCase):

    def test_get_1(self):
        a = AvgPartition([1, 2, 3, 4], 2)
        self.assertEqual(a.get(0), [1, 2])

    def test_get_2(self):
        a = AvgPartition([1, 2, 3, 4], 2)
        self.assertEqual(a.get(1), [3, 4])

    def test_get_3(self):
        a = AvgPartition([1, 2, 3], 1)
        result = a.get(0)
        self.assertIsInstance(result, list)
        self.assertEqual(result, [1, 2, 3])

    def test_get_4(self):
        lst = [1, 2, 3, 4, 5]
        a = AvgPartition(lst, 2)
        first = a.get(0)
        second = a.get(1)
        self.assertEqual(sorted([len(first), len(second)]), [2, 3])
        self.assertEqual(first + second, lst)

    def test_get_5(self):
        lst = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
        a = AvgPartition(lst, 3)
        blocks = [a.get(i) for i in range(3)]
        lengths = [len(b) for b in blocks]
        self.assertEqual(sum(lengths), len(lst))
        self.assertLessEqual(max(lengths) - min(lengths), 1)
        combined = []
        for b in blocks:
            combined.extend(b)
        self.assertEqual(combined, lst)