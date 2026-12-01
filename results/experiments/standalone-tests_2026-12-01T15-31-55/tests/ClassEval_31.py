import unittest


import unittest

class AgentTest_correlation_coefficient(unittest.TestCase):

    def test_correlation_coefficient_1(self):
        # Docstring example: [1, 2, 3] and [4, 5, 6] are perfectly linearly related.
        result = DataStatistics4.correlation_coefficient([1, 2, 3], [4, 5, 6])
        self.assertAlmostEqual(result, 1.0, places=7)

    def test_correlation_coefficient_2(self):
        # Perfect positive linear relationship (second set is a scaled copy).
        result = DataStatistics4.correlation_coefficient([1, 2, 3, 4], [2, 4, 6, 8])
        self.assertAlmostEqual(result, 1.0, places=7)

    def test_correlation_coefficient_3(self):
        # Perfect negative linear relationship.
        result = DataStatistics4.correlation_coefficient([1, 2, 3], [3, 2, 1])
        self.assertAlmostEqual(result, -1.0, places=7)

    def test_correlation_coefficient_4(self):
        # Correlation coefficient is symmetric: swapping the two data sets gives the same value.
        data1 = [1, 3, 2, 5, 4]
        data2 = [2, 1, 4, 3, 7]
        forward = DataStatistics4.correlation_coefficient(data1, data2)
        backward = DataStatistics4.correlation_coefficient(data2, data1)
        self.assertAlmostEqual(forward, backward, places=7)

    def test_correlation_coefficient_5(self):
        # The method returns a float, as stated in the specification.
        result = DataStatistics4.correlation_coefficient([1, 2, 3], [4, 5, 6])
        self.assertIsInstance(result, float)

import unittest

import unittest

class AgentTest_skewness(unittest.TestCase):

    def test_skewness_1(self):
        # Docstring example: skewness([1, 2, 5]) is 2.3760224064818463.
        result = DataStatistics4.skewness([1, 2, 5])
        self.assertAlmostEqual(result, 2.3760224064818463, places=7)

    def test_skewness_2(self):
        # A symmetric data set has zero skewness.
        result = DataStatistics4.skewness([1, 2, 3, 4, 5])
        self.assertAlmostEqual(result, 0.0, places=7)

    def test_skewness_3(self):
        # Negating every value reflects the distribution, so the skewness changes sign.
        original = DataStatistics4.skewness([1, 2, 5])
        negated = DataStatistics4.skewness([-1, -2, -5])
        self.assertAlmostEqual(negated, -original, places=7)

    def test_skewness_4(self):
        # Adding a constant to every value shifts the data but does not change its shape.
        base = DataStatistics4.skewness([1, 2, 5])
        shifted = DataStatistics4.skewness([11, 12, 15])
        self.assertAlmostEqual(shifted, base, places=7)

    def test_skewness_5(self):
        # The method returns a float, as stated in the specification.
        result = DataStatistics4.skewness([1, 2, 5])
        self.assertIsInstance(result, float)

import unittest

class AgentTest_kurtosis(unittest.TestCase):

    def test_kurtosis_1(self):
        # Docstring example: kurtosis([1, 20, 100]) is -1.5000000000000007.
        result = DataStatistics4.kurtosis([1, 20, 100])
        self.assertAlmostEqual(result, -1.5000000000000007, places=7)

    def test_kurtosis_2(self):
        # The method returns a float, as stated in the specification.
        result = DataStatistics4.kurtosis([1, 20, 100])
        self.assertIsInstance(result, float)

    def test_kurtosis_3(self):
        # Negating every value reflects the distribution; the fourth-power
        # moment is unchanged, so the kurtosis stays the same.
        original = DataStatistics4.kurtosis([1, 20, 100])
        negated = DataStatistics4.kurtosis([-1, -20, -100])
        self.assertAlmostEqual(negated, original, places=7)

    def test_kurtosis_4(self):
        # Adding a constant to every value shifts the data but does not change its shape.
        base = DataStatistics4.kurtosis([1, 20, 100])
        shifted = DataStatistics4.kurtosis([11, 30, 110])
        self.assertAlmostEqual(shifted, base, places=7)

    def test_kurtosis_5(self):
        # Multiplying every value by a positive constant rescales the data but does not change its shape.
        base = DataStatistics4.kurtosis([1, 20, 100])
        scaled = DataStatistics4.kurtosis([2, 40, 200])
        self.assertAlmostEqual(scaled, base, places=7)

import math

import unittest

class AgentTest_pdf(unittest.TestCase):

    def test_pdf_1(self):
        # Docstring example: pdf([1, 2, 3], 1, 1) is
        # [0.3989422804014327, 0.24197072451914337, 0.05399096651318806].
        result = DataStatistics4.pdf([1, 2, 3], 1, 1)
        expected = [0.3989422804014327, 0.24197072451914337, 0.05399096651318806]
        self.assertEqual(len(result), len(expected))
        for r, e in zip(result, expected):
            self.assertAlmostEqual(r, e, places=7)

    def test_pdf_2(self):
        # The method returns a list with one density value per input element.
        result = DataStatistics4.pdf([0, 1, 2, 3, 4], 2, 1.5)
        self.assertIsInstance(result, list)
        self.assertEqual(len(result), 5)
        for value in result:
            self.assertIsInstance(value, float)

    def test_pdf_3(self):
        # The normal density is symmetric about mu: points equally far
        # from mu on either side have the same density.
        result = DataStatistics4.pdf([3, 7], 5, 2)
        self.assertAlmostEqual(result[0], result[1], places=7)

    def test_pdf_4(self):
        # The density is maximal at the mean, where it equals
        # 1 / (sigma * sqrt(2 * pi)).
        result = DataStatistics4.pdf([0], 0, 2)
        expected = 1.0 / (2 * math.sqrt(2 * math.pi))
        self.assertAlmostEqual(result[0], expected, places=7)

    def test_pdf_5(self):
        # Scaling: for a normal density with standard deviation sigma,
        # pdf(x, mu, sigma) = standard_pdf((x - mu) / sigma) / sigma.
        result = DataStatistics4.pdf([2, 4], 0, 2)
        standard = lambda z: math.exp(-0.5 * z * z) / math.sqrt(2 * math.pi)
        expected = [standard(2 / 2) / 2, standard(4 / 2) / 2]
        for r, e in zip(result, expected):
            self.assertAlmostEqual(r, e, places=7)