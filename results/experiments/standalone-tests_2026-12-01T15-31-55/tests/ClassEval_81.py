import unittest


import unittest

class AgentTest_median(unittest.TestCase):

    def test_median_1(self):
        self.assertEqual(Statistics3.median([1, 2, 3, 4]), 2.5)

    def test_median_2(self):
        self.assertEqual(Statistics3.median([1, 2, 3]), 2.0)

    def test_median_3(self):
        self.assertEqual(Statistics3.median([5, 1, 3]), 3.0)

    def test_median_4(self):
        self.assertEqual(Statistics3.median([7]), 7.0)

    def test_median_5(self):
        result = Statistics3.median([10, 30, 20])
        self.assertIsInstance(result, float)
        self.assertEqual(result, 20.0)

import unittest

class AgentTest_mode(unittest.TestCase):

    def test_mode_1(self):
        self.assertEqual(Statistics3.mode([1, 2, 3, 3]), [3])

    def test_mode_2(self):
        result = Statistics3.mode([4, 4, 5])
        self.assertIsInstance(result, list)
        self.assertEqual(result, [4])

    def test_mode_3(self):
        self.assertEqual(sorted(Statistics3.mode([1, 1, 2, 2, 3])), [1, 2])

    def test_mode_4(self):
        self.assertEqual(Statistics3.mode([-1, -1, 0, 5, -1]), [-1])

    def test_mode_5(self):
        self.assertEqual(Statistics3.mode([2, 2, 2, 6, 6, 7]), [2])

import unittest

class AgentTest_mean(unittest.TestCase):

    def test_mean_1(self):
        self.assertEqual(Statistics3.mean([1, 2, 3]), 2.0)

    def test_mean_2(self):
        result = Statistics3.mean([1, 2, 3])
        self.assertIsInstance(result, float)

    def test_mean_3(self):
        self.assertEqual(Statistics3.mean([7]), 7.0)

    def test_mean_4(self):
        self.assertEqual(Statistics3.mean([-1, -2, -3]), -2.0)

    def test_mean_5(self):
        self.assertAlmostEqual(Statistics3.mean([1, 2, 3, 4]), 2.5)

import unittest

class AgentTest_correlation(unittest.TestCase):

    def test_correlation_1(self):
        self.assertAlmostEqual(Statistics3.correlation([1, 2, 3], [4, 5, 6]), 1.0)

    def test_correlation_2(self):
        self.assertAlmostEqual(Statistics3.correlation([1, 2, 3], [6, 5, 4]), -1.0)

    def test_correlation_3(self):
        result = Statistics3.correlation([1, 2, 3, 4, 5], [2, 4, 5, 4, 5])
        self.assertIsInstance(result, float)
        self.assertAlmostEqual(result, 0.7745966692414834)

    def test_correlation_4(self):
        self.assertAlmostEqual(Statistics3.correlation([1, 2, 3], [10, 20, 30]), 1.0)

    def test_correlation_5(self):
        self.assertAlmostEqual(Statistics3.correlation([1, 2, 3, 4], [1, 2, 3, 4]), 1.0)

import unittest

class AgentTest_correlation_matrix(unittest.TestCase):

    def test_correlation_matrix_1(self):
        result = Statistics3.correlation_matrix([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
        expected = [[1.0, 1.0, 1.0], [1.0, 1.0, 1.0], [1.0, 1.0, 1.0]]
        self.assertEqual(len(result), 3)
        for i in range(3):
            self.assertEqual(len(result[i]), 3)
            for j in range(3):
                self.assertAlmostEqual(result[i][j], expected[i][j])

    def test_correlation_matrix_2(self):
        result = Statistics3.correlation_matrix([[1, 2, 3], [6, 5, 4]])
        self.assertEqual(len(result), 2)
        self.assertEqual(len(result[0]), 2)
        self.assertEqual(len(result[1]), 2)

    def test_correlation_matrix_3(self):
        result = Statistics3.correlation_matrix([[1, 2, 3, 4], [2, 4, 5, 4], [9, 1, 7, 3]])
        self.assertEqual(len(result), 3)
        for i in range(3):
            self.assertAlmostEqual(result[i][i], 1.0)

    def test_correlation_matrix_4(self):
        result = Statistics3.correlation_matrix([[1, 2, 3], [6, 5, 4]])
        self.assertAlmostEqual(result[0][1], -1.0)
        self.assertAlmostEqual(result[1][0], -1.0)
        self.assertAlmostEqual(result[0][0], 1.0)
        self.assertAlmostEqual(result[1][1], 1.0)

    def test_correlation_matrix_5(self):
        result = Statistics3.correlation_matrix([[1, 2, 3, 4, 5], [2, 4, 5, 4, 5]])
        self.assertAlmostEqual(result[0][1], 0.7745966692414834)
        self.assertAlmostEqual(result[1][0], 0.7745966692414834)
        self.assertAlmostEqual(result[0][0], 1.0)
        self.assertAlmostEqual(result[1][1], 1.0)

import math

import unittest

class AgentTest_standard_deviation(unittest.TestCase):

    def test_standard_deviation_1(self):
        self.assertAlmostEqual(Statistics3.standard_deviation([1, 2, 3]), 1.0)

    def test_standard_deviation_2(self):
        self.assertAlmostEqual(Statistics3.standard_deviation([1, 2, 3, 4]), math.sqrt(5 / 3))

    def test_standard_deviation_3(self):
        result = Statistics3.standard_deviation([1, 2, 3])
        self.assertIsInstance(result, float)

    def test_standard_deviation_4(self):
        self.assertAlmostEqual(Statistics3.standard_deviation([5, 5, 5]), 0.0)

    def test_standard_deviation_5(self):
        self.assertAlmostEqual(Statistics3.standard_deviation([2, 4, 6]), 2.0)

import math

import unittest

class AgentTest_z_score(unittest.TestCase):

    def test_z_score_1(self):
        result = Statistics3.z_score([1, 2, 3, 4])
        expected = [-1.161895003862225, -0.3872983346207417, 0.3872983346207417, 1.161895003862225]
        self.assertEqual(len(result), 4)
        for i in range(4):
            self.assertAlmostEqual(result[i], expected[i])

    def test_z_score_2(self):
        result = Statistics3.z_score([1, 2, 3, 4])
        self.assertIsInstance(result, list)
        for value in result:
            self.assertIsInstance(value, float)

    def test_z_score_3(self):
        result = Statistics3.z_score([1, 2, 3, 4, 5])
        self.assertAlmostEqual(result[0], -2 / math.sqrt(2.5))
        self.assertAlmostEqual(result[2], 0.0)
        self.assertAlmostEqual(result[4], 2 / math.sqrt(2.5))
        self.assertAlmostEqual(sum(result), 0.0)

    def test_z_score_4(self):
        result = Statistics3.z_score([11, 12, 13, 14])
        expected = [-1.161895003862225, -0.3872983346207417, 0.3872983346207417, 1.161895003862225]
        for i in range(4):
            self.assertAlmostEqual(result[i], expected[i])

    def test_z_score_5(self):
        result = Statistics3.z_score([2, 4, 6, 8])
        expected = [-1.161895003862225, -0.3872983346207417, 0.3872983346207417, 1.161895003862225]
        for i in range(4):
            self.assertAlmostEqual(result[i], expected[i])