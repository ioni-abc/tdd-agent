import unittest


import unittest

class AgentTest_add(unittest.TestCase):

    def test_add_1(self):
        result = ComplexCalculator.add(1+2j, 3+4j)
        self.assertEqual(result, 4+6j)
        self.assertIsInstance(result, complex)

    def test_add_2(self):
        self.assertEqual(ComplexCalculator.add(5+7j, 0j), 5+7j)
        self.assertEqual(ComplexCalculator.add(0j, 5+7j), 5+7j)

    def test_add_3(self):
        self.assertEqual(ComplexCalculator.add(-1-2j, -3-4j), -4-6j)

    def test_add_4(self):
        self.assertEqual(ComplexCalculator.add(2+3j, -2-3j), 0j)

    def test_add_5(self):
        self.assertEqual(ComplexCalculator.add(1.5+2.5j, 0.25+0.5j), 1.75+3j)

class AgentTest_subtract(unittest.TestCase):

    def test_subtract_1(self):
        result = ComplexCalculator.subtract(1+2j, 3+4j)
        self.assertEqual(result, -2-2j)
        self.assertIsInstance(result, complex)

    def test_subtract_2(self):
        self.assertEqual(ComplexCalculator.subtract(5+7j, 0j), 5+7j)
        self.assertEqual(ComplexCalculator.subtract(0j, 5+7j), -5-7j)

    def test_subtract_3(self):
        self.assertEqual(ComplexCalculator.subtract(-1-2j, -1-2j), 0j)

    def test_subtract_4(self):
        self.assertEqual(ComplexCalculator.subtract(3+4j, 1+2j), 2+2j)
        self.assertEqual(ComplexCalculator.subtract(1+2j, 3+4j), -2-2j)

    def test_subtract_5(self):
        self.assertEqual(ComplexCalculator.subtract(1.5+2.5j, 0.25+0.5j), 1.25+2j)

import unittest

class AgentTest_multiply(unittest.TestCase):

    def test_multiply_1(self):
        result = ComplexCalculator.multiply(1+2j, 3+4j)
        self.assertEqual(result, -5+10j)
        self.assertIsInstance(result, complex)

    def test_multiply_2(self):
        self.assertEqual(ComplexCalculator.multiply(5+7j, 0j), 0j)
        self.assertEqual(ComplexCalculator.multiply(0j, 5+7j), 0j)

    def test_multiply_3(self):
        self.assertEqual(ComplexCalculator.multiply(1+0j, -3+2j), -3+2j)
        self.assertEqual(ComplexCalculator.multiply(-3+2j, 1+0j), -3+2j)

    def test_multiply_4(self):
        self.assertEqual(ComplexCalculator.multiply(1j, 1j), -1+0j)
        self.assertEqual(ComplexCalculator.multiply(2j, 3j), -6+0j)

    def test_multiply_5(self):
        self.assertEqual(ComplexCalculator.multiply(1.5+2.5j, 0.25+0.5j), -0.875+1.375j)

import unittest

class AgentTest_divide(unittest.TestCase):

    def test_divide_1(self):
        result = ComplexCalculator.divide(1+2j, 3+4j)
        self.assertAlmostEqual(result.real, 0.44)
        self.assertAlmostEqual(result.imag, 0.08)
        self.assertIsInstance(result, complex)

    def test_divide_2(self):
        result = ComplexCalculator.divide(5+7j, 1+0j)
        self.assertAlmostEqual(result.real, 5)
        self.assertAlmostEqual(result.imag, 7)
        result = ComplexCalculator.divide(0j, 5+7j)
        self.assertAlmostEqual(result.real, 0)
        self.assertAlmostEqual(result.imag, 0)

    def test_divide_3(self):
        result = ComplexCalculator.divide(-1-2j, -1-2j)
        self.assertAlmostEqual(result.real, 1)
        self.assertAlmostEqual(result.imag, 0)

    def test_divide_4(self):
        result = ComplexCalculator.divide(3+4j, 1j)
        self.assertAlmostEqual(result.real, 4)
        self.assertAlmostEqual(result.imag, -3)

    def test_divide_5(self):
        result = ComplexCalculator.divide(1.5+2.5j, 0.25+0.5j)
        self.assertAlmostEqual(result.real, 5.2)
        self.assertAlmostEqual(result.imag, -0.4)