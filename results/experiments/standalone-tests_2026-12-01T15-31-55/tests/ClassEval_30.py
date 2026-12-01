import unittest


import unittest

import numpy as np

class AgentTest_get_sum(unittest.TestCase):

    def test_get_sum_1(self):
        ds2 = DataStatistics2([1, 2, 3, 4])
        self.assertEqual(ds2.get_sum(), 10)

    def test_get_sum_2(self):
        ds2 = DataStatistics2([-5, 10, -3])
        self.assertEqual(ds2.get_sum(), 2)

    def test_get_sum_3(self):
        ds2 = DataStatistics2([0.5, 1.25, 2.25])
        self.assertAlmostEqual(ds2.get_sum(), 4.0)

    def test_get_sum_4(self):
        ds2 = DataStatistics2([7])
        self.assertEqual(ds2.get_sum(), 7)

    def test_get_sum_5(self):
        ds2 = DataStatistics2(list(range(1, 101)))
        self.assertEqual(ds2.get_sum(), 5050)

import unittest

import numpy as np

class AgentTest_get_min(unittest.TestCase):

    def test_get_min_1(self):
        ds2 = DataStatistics2([1, 2, 3, 4])
        self.assertEqual(ds2.get_min(), 1)

    def test_get_min_2(self):
        ds2 = DataStatistics2([-5, 10, -3])
        self.assertEqual(ds2.get_min(), -5)

    def test_get_min_3(self):
        ds2 = DataStatistics2([0.5, 1.25, 0.125, 2.25])
        self.assertAlmostEqual(ds2.get_min(), 0.125)

    def test_get_min_4(self):
        ds2 = DataStatistics2([7])
        self.assertEqual(ds2.get_min(), 7)

    def test_get_min_5(self):
        ds2 = DataStatistics2([4, 2, 9, 2, 8])
        self.assertEqual(ds2.get_min(), 2)

import unittest

import numpy as np

class AgentTest_get_max(unittest.TestCase):

    def test_get_max_1(self):
        ds2 = DataStatistics2([1, 2, 3, 4])
        self.assertEqual(ds2.get_max(), 4)

    def test_get_max_2(self):
        ds2 = DataStatistics2([-5, 10, -3])
        self.assertEqual(ds2.get_max(), 10)

    def test_get_max_3(self):
        ds2 = DataStatistics2([0.5, 1.25, 0.125, 2.25])
        self.assertAlmostEqual(ds2.get_max(), 2.25)

    def test_get_max_4(self):
        ds2 = DataStatistics2([7])
        self.assertEqual(ds2.get_max(), 7)

    def test_get_max_5(self):
        ds2 = DataStatistics2([4, 9, 2, 9, 8])
        self.assertEqual(ds2.get_max(), 9)

import unittest

class AgentTest_get_variance(unittest.TestCase):

    def test_get_variance_1(self):
        ds2 = DataStatistics2([1, 2, 3, 4])
        self.assertAlmostEqual(ds2.get_variance(), 1.25, places=2)

    def test_get_variance_2(self):
        ds2 = DataStatistics2([7])
        self.assertAlmostEqual(ds2.get_variance(), 0.0, places=2)

    def test_get_variance_3(self):
        ds2 = DataStatistics2([2, 2, 2, 2])
        self.assertAlmostEqual(ds2.get_variance(), 0.0, places=2)

    def test_get_variance_4(self):
        ds2 = DataStatistics2([-5, 10, -3])
        self.assertAlmostEqual(ds2.get_variance(), 44.22, places=2)

    def test_get_variance_5(self):
        ds2 = DataStatistics2(list(range(1, 101)))
        self.assertAlmostEqual(ds2.get_variance(), 833.25, places=2)

import unittest

class AgentTest_get_std_deviation(unittest.TestCase):

    def test_get_std_deviation_1(self):
        ds2 = DataStatistics2([1, 2, 3, 4])
        self.assertAlmostEqual(ds2.get_std_deviation(), 1.12, places=2)

    def test_get_std_deviation_2(self):
        ds2 = DataStatistics2([7])
        self.assertAlmostEqual(ds2.get_std_deviation(), 0.0, places=2)

    def test_get_std_deviation_3(self):
        ds2 = DataStatistics2([2, 2, 2, 2])
        self.assertAlmostEqual(ds2.get_std_deviation(), 0.0, places=2)

    def test_get_std_deviation_4(self):
        ds2 = DataStatistics2([-5, 10, -3])
        self.assertAlmostEqual(ds2.get_std_deviation(), 6.65, places=2)

    def test_get_std_deviation_5(self):
        ds2 = DataStatistics2(list(range(1, 101)))
        self.assertAlmostEqual(ds2.get_std_deviation(), 28.87, places=2)

import unittest

import numpy as np

class AgentTest_get_correlation(unittest.TestCase):

    def test_get_correlation_1(self):
        ds2 = DataStatistics2([1, 2, 3, 4])
        self.assertAlmostEqual(ds2.get_correlation(), 1.0)

    def test_get_correlation_2(self):
        ds2 = DataStatistics2([1, 2, 3, 4])
        result = ds2.get_correlation()
        self.assertIsInstance(result, float)

    def test_get_correlation_3(self):
        ds2 = DataStatistics2([4, 1, 3, 2])
        result = ds2.get_correlation()
        self.assertTrue(np.isfinite(result))
        self.assertGreaterEqual(result, -1.0)
        self.assertLessEqual(result, 1.0)

    def test_get_correlation_4(self):
        ds2 = DataStatistics2([3, 1, 4, 1, 5, 9, 2, 6])
        result = ds2.get_correlation()
        self.assertGreaterEqual(result, -1.0)
        self.assertLessEqual(result, 1.0)

    def test_get_correlation_5(self):
        ds2 = DataStatistics2([1, 2, 3, 4])
        first = ds2.get_correlation()
        second = ds2.get_correlation()
        self.assertAlmostEqual(first, second)