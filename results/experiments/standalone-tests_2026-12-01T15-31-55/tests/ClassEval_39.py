import unittest


import unittest

class AgentTest_is_operator(unittest.TestCase):

    def test_is_operator_1(self):
        self.assertTrue(ExpressionCalculator.is_operator("+"))
        self.assertTrue(ExpressionCalculator.is_operator("-"))

    def test_is_operator_2(self):
        self.assertTrue(ExpressionCalculator.is_operator("*"))
        self.assertTrue(ExpressionCalculator.is_operator("/"))
        self.assertTrue(ExpressionCalculator.is_operator("%"))

    def test_is_operator_3(self):
        self.assertTrue(ExpressionCalculator.is_operator("("))
        self.assertTrue(ExpressionCalculator.is_operator(")"))

    def test_is_operator_4(self):
        for digit in "0123456789":
            with self.subTest(digit=digit):
                self.assertFalse(ExpressionCalculator.is_operator(digit))

    def test_is_operator_5(self):
        for char in ["a", "Z", " ", "=", "^", "."]:
            with self.subTest(char=char):
                self.assertFalse(ExpressionCalculator.is_operator(char))

import unittest

class AgentTest_compare(unittest.TestCase):

    def test_compare_1(self):
        calc = ExpressionCalculator()
        self.assertTrue(calc.compare("+", "-"))
        self.assertTrue(calc.compare("-", "+"))

    def test_compare_2(self):
        calc = ExpressionCalculator()
        for cur, peek in [("*", "+"), ("*", "-"), ("/", "+"), ("/", "-"), ("%", "+"), ("%", "-")]:
            with self.subTest(cur=cur, peek=peek):
                self.assertTrue(calc.compare(cur, peek))

    def test_compare_3(self):
        calc = ExpressionCalculator()
        for cur, peek in [("+", "*"), ("+", "/"), ("+", "%"), ("-", "*"), ("-", "/"), ("-", "%")]:
            with self.subTest(cur=cur, peek=peek):
                self.assertFalse(calc.compare(cur, peek))

    def test_compare_4(self):
        calc = ExpressionCalculator()
        for cur, peek in [("*", "/"), ("/", "*"), ("*", "%"), ("%", "*"), ("/", "%"), ("%", "/")]:
            with self.subTest(cur=cur, peek=peek):
                self.assertTrue(calc.compare(cur, peek))

    def test_compare_5(self):
        calc = ExpressionCalculator()
        for op in ["+", "-", "*", "/", "%"]:
            with self.subTest(op=op):
                self.assertTrue(calc.compare(op, op))

import unittest

class AgentTest_prepare(unittest.TestCase):

    def test_prepare_1(self):
        calc = ExpressionCalculator()
        calc.prepare("2+3*4")
        self.assertEqual(list(calc.postfix_stack), ['2', '3', '4', '*', '+'])

    def test_prepare_2(self):
        calc = ExpressionCalculator()
        calc.prepare("2*3+4")
        self.assertEqual(list(calc.postfix_stack), ['2', '3', '*', '4', '+'])

    def test_prepare_3(self):
        calc = ExpressionCalculator()
        calc.prepare("2-3+4")
        self.assertEqual(list(calc.postfix_stack), ['2', '3', '-', '4', '+'])

    def test_prepare_4(self):
        calc = ExpressionCalculator()
        calc.prepare("12+345")
        self.assertEqual(list(calc.postfix_stack), ['12', '345', '+'])

    def test_prepare_5(self):
        calc = ExpressionCalculator()
        calc.prepare("2 + 3 * 4")
        self.assertEqual(list(calc.postfix_stack), ['2', '3', '4', '*', '+'])

import unittest

class AgentTest__calculate(unittest.TestCase):

    def test__calculate_1(self):
        result = ExpressionCalculator._calculate("2", "3", "+")
        self.assertEqual(float(result), 5.0)

    def test__calculate_2(self):
        result = ExpressionCalculator._calculate("7", "4", "-")
        self.assertEqual(float(result), 3.0)

    def test__calculate_3(self):
        result = ExpressionCalculator._calculate("3", "4", "*")
        self.assertEqual(float(result), 12.0)

    def test__calculate_4(self):
        result = ExpressionCalculator._calculate("7", "2", "/")
        self.assertEqual(float(result), 3.5)

    def test__calculate_5(self):
        result = ExpressionCalculator._calculate("7", "3", "%")
        self.assertEqual(float(result), 1.0)

class AgentTest_transform(unittest.TestCase):

    def test_transform_1(self):
        self.assertEqual(ExpressionCalculator.transform("2 + 3 * 4"), "2+3*4")

    def test_transform_2(self):
        self.assertEqual(ExpressionCalculator.transform("2+3*4"), "2+3*4")

    def test_transform_3(self):
        self.assertEqual(ExpressionCalculator.transform("12 + 345"), "12+345")

    def test_transform_4(self):
        self.assertEqual(ExpressionCalculator.transform("(2 + 3) * 4"), "(2+3)*4")

    def test_transform_5(self):
        self.assertEqual(ExpressionCalculator.transform("7 % 3 / 2 - 1"), "7%3/2-1")

import unittest

class AgentTest_calculate(unittest.TestCase):

    def test_calculate_1(self):
        calc = ExpressionCalculator()
        result = calc.calculate("2 + 3 * 4")
        self.assertEqual(result, 14.0)

    def test_calculate_2(self):
        calc = ExpressionCalculator()
        result = calc.calculate("(2 + 3) * 4")
        self.assertEqual(result, 20.0)

    def test_calculate_3(self):
        calc = ExpressionCalculator()
        result = calc.calculate("7 / 2")
        self.assertEqual(result, 3.5)

    def test_calculate_4(self):
        calc = ExpressionCalculator()
        result = calc.calculate("10 - 4 - 3")
        self.assertEqual(result, 3.0)

    def test_calculate_5(self):
        calc = ExpressionCalculator()
        result = calc.calculate("7 % 3")
        self.assertIsInstance(result, float)
        self.assertEqual(result, 1.0)