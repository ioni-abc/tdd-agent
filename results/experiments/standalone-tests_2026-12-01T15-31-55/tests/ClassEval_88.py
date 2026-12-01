import unittest


import unittest

class AgentTest_factorial(unittest.TestCase):

    def setUp(self):
        self.calc = TriCalculator()

    def test_factorial_1(self):
        self.assertEqual(self.calc.factorial(5), 120)

    def test_factorial_2(self):
        self.assertEqual(self.calc.factorial(1), 1)

    def test_factorial_3(self):
        self.assertEqual(self.calc.factorial(3), 6)

    def test_factorial_4(self):
        self.assertEqual(self.calc.factorial(10), 3628800)

    def test_factorial_5(self):
        result = self.calc.factorial(4)
        self.assertIsInstance(result, int)
        self.assertEqual(result, 24)

import unittest

from math import pi, fabs

class AgentTest_taylor(unittest.TestCase):

    def setUp(self):
        self.calc = TriCalculator()

    def test_taylor_1(self):
        self.assertAlmostEqual(self.calc.taylor(60, 50), 0.5, places=10)

    def test_taylor_2(self):
        self.assertAlmostEqual(self.calc.taylor(0, 10), 1.0, places=10)

    def test_taylor_3(self):
        self.assertAlmostEqual(self.calc.taylor(180, 50), -1.0, places=10)

    def test_taylor_4(self):
        self.assertAlmostEqual(self.calc.taylor(90, 50), 0.0, places=10)

    def test_taylor_5(self):
        result = self.calc.taylor(60, 50)
        self.assertIsInstance(result, float)
        self.assertLess(fabs(result - 0.5), 1e-10)

import unittest

import math

class AgentTest_cos(unittest.TestCase):

    def setUp(self):
        self.calc = TriCalculator()

    def test_cos_1(self):
        self.assertAlmostEqual(self.calc.cos(60), 0.5, places=10)

    def test_cos_2(self):
        self.assertAlmostEqual(self.calc.cos(0), 1.0, places=10)

    def test_cos_3(self):
        self.assertAlmostEqual(self.calc.cos(180), -1.0, places=10)

    def test_cos_4(self):
        self.assertAlmostEqual(self.calc.cos(90), 0.0, places=10)

    def test_cos_5(self):
        result = self.calc.cos(60)
        self.assertIsInstance(result, float)
        self.assertAlmostEqual(result, 0.5, places=10)

import unittest

class AgentTest_sin(unittest.TestCase):

    def setUp(self):
        self.calc = TriCalculator()

    def test_sin_1(self):
        self.assertAlmostEqual(self.calc.sin(30), 0.5, places=10)

    def test_sin_2(self):
        self.assertAlmostEqual(self.calc.sin(0), 0.0, places=10)

    def test_sin_3(self):
        self.assertAlmostEqual(self.calc.sin(90), 1.0, places=10)

    def test_sin_4(self):
        self.assertAlmostEqual(self.calc.sin(180), 0.0, places=10)

    def test_sin_5(self):
        result = self.calc.sin(30)
        self.assertIsInstance(result, float)
        self.assertAlmostEqual(result, 0.5, places=10)

import unittest

import math

class AgentTest_tan(unittest.TestCase):

    def setUp(self):
        self.calc = TriCalculator()

    def test_tan_1(self):
        self.assertAlmostEqual(self.calc.tan(45), 1.0, places=10)

    def test_tan_2(self):
        self.assertAlmostEqual(self.calc.tan(0), 0.0, places=10)

    def test_tan_3(self):
        self.assertAlmostEqual(self.calc.tan(30), 1 / math.sqrt(3), places=10)

    def test_tan_4(self):
        self.assertAlmostEqual(self.calc.tan(60), math.sqrt(3), places=10)

    def test_tan_5(self):
        result = self.calc.tan(45)
        self.assertIsInstance(result, float)
        self.assertAlmostEqual(result, 1.0, places=10)