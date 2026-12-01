import unittest


import unittest

import numpy as np

class AgentTest_kappa(unittest.TestCase):

    def test_kappa_1(self):
        # Example from the docstring of kappa
        result = KappaCalculator.kappa([[2, 1, 1], [1, 2, 1], [1, 1, 2]], 3)
        self.assertAlmostEqual(result, 0.25, places=7)

    def test_kappa_2(self):
        # Perfect agreement: all observations on the diagonal
        result = KappaCalculator.kappa([[5, 0], [0, 5]], 2)
        self.assertAlmostEqual(result, 1.0, places=7)

    def test_kappa_3(self):
        # Agreement exactly at chance level: observed agreement equals expected agreement
        result = KappaCalculator.kappa([[25, 25], [25, 25]], 2)
        self.assertAlmostEqual(result, 0.0, places=7)

    def test_kappa_4(self):
        # Asymmetric 2x2 matrix with unequal marginals
        # po = 35/50 = 0.7, pe = 0.5, kappa = (0.7 - 0.5) / (1 - 0.5) = 0.4
        result = KappaCalculator.kappa([[20, 5], [10, 15]], 2)
        self.assertAlmostEqual(result, 0.4, places=7)

    def test_kappa_5(self):
        # Non-symmetric 3x3 matrix with N = 30
        # po = 23/30, pe = 310/900, kappa = (690 - 310) / (900 - 310) = 38/59
        result = KappaCalculator.kappa([[10, 2, 0], [1, 8, 1], [0, 3, 5]], 3)
        self.assertAlmostEqual(result, 38 / 59, places=7)

import unittest

import unittest

import numpy as np

class AgentTest_fleiss_kappa(unittest.TestCase):

    def test_fleiss_kappa_1(self):
        # Example from the docstring of fleiss_kappa
        data = [[0, 0, 0, 0, 14],
                [0, 2, 6, 4, 2],
                [0, 0, 3, 5, 6],
                [0, 3, 9, 2, 0],
                [2, 2, 8, 1, 1],
                [7, 7, 0, 0, 0],
                [3, 2, 6, 3, 0],
                [2, 5, 3, 2, 2],
                [6, 5, 2, 1, 0],
                [0, 2, 2, 3, 7]]
        result = KappaCalculator.fleiss_kappa(data, 10, 5, 14)
        self.assertAlmostEqual(result, 0.20993070442195522, places=7)

    def test_fleiss_kappa_2(self):
        # Perfect agreement: every sample has all 4 raters in the same category,
        # and the categories are spread evenly across samples.
        # P_i = 1 for all samples, P_bar = 1; p_j = 1/3 each, P_e = 1/3
        # kappa = (1 - 1/3) / (1 - 1/3) = 1.0
        data = [[4, 0, 0],
                [0, 4, 0],
                [0, 0, 4]]
        result = KappaCalculator.fleiss_kappa(data, 3, 3, 4)
        self.assertAlmostEqual(result, 1.0, places=7)

    def test_fleiss_kappa_3(self):
        # Agreement exactly at chance level
        # Rows [2,0],[0,2],[1,1],[1,1] with n = 2:
        # P_i = 1, 1, 0, 0 -> P_bar = 0.5; p_1 = p_2 = 0.5 -> P_e = 0.5
        # kappa = (0.5 - 0.5) / (1 - 0.5) = 0.0
        data = [[2, 0],
                [0, 2],
                [1, 1],
                [1, 1]]
        result = KappaCalculator.fleiss_kappa(data, 4, 2, 2)
        self.assertAlmostEqual(result, 0.0, places=7)

    def test_fleiss_kappa_4(self):
        # Systematic disagreement: each sample splits the two raters evenly
        # P_i = 0 for all samples -> P_bar = 0; p_1 = p_2 = 0.5 -> P_e = 0.5
        # kappa = (0 - 0.5) / (1 - 0.5) = -1.0
        data = [[1, 1],
                [1, 1]]
        result = KappaCalculator.fleiss_kappa(data, 2, 2, 2)
        self.assertAlmostEqual(result, -1.0, places=7)

    def test_fleiss_kappa_5(self):
        # Non-trivial hand-computed example with n = 3 raters, N = 3 samples, k = 2 categories
        # Rows [3,0], [0,3], [2,1]
        # P_i = 1, 1, 1/3 -> P_bar = 7/9
        # p_1 = 5/9, p_2 = 4/9 -> P_e = 41/81
        # kappa = (63/81 - 41/81) / (1 - 41/81) = 22/40 = 0.55
        data = [[3, 0],
                [0, 3],
                [2, 1]]
        result = KappaCalculator.fleiss_kappa(data, 3, 2, 3)
        self.assertAlmostEqual(result, 0.55, places=7)