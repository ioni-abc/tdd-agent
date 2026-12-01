import unittest


import unittest

class AgentTest_precedence(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()

    def test_precedence_1(self):
        # Example from the docstring: precedence('+') returns 1
        self.assertEqual(self.calculator.precedence('+'), 1)

    def test_precedence_2(self):
        # Example from the docstring: precedence('^') returns 3
        self.assertEqual(self.calculator.precedence('^'), 3)

    def test_precedence_3(self):
        # '/' and '*' have a greater priority than '+' and '-'
        add = self.calculator.precedence('+')
        subtract = self.calculator.precedence('-')
        multiply = self.calculator.precedence('*')
        divide = self.calculator.precedence('/')
        self.assertGreater(multiply, add)
        self.assertGreater(multiply, subtract)
        self.assertGreater(divide, add)
        self.assertGreater(divide, subtract)

    def test_precedence_4(self):
        # '^' has a greater priority than '/' and '*'
        power = self.calculator.precedence('^')
        multiply = self.calculator.precedence('*')
        divide = self.calculator.precedence('/')
        self.assertGreater(power, multiply)
        self.assertGreater(power, divide)

    def test_precedence_5(self):
        # Operators other than + - * / ^ have no priority: return 0 (an int)
        for operator in ['%', '(', ')', 'x', '']:
            result = self.calculator.precedence(operator)
            self.assertEqual(result, 0)
            self.assertIsInstance(result, int)

import unittest

class AgentTest_apply_operator(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()

    def test_apply_operator_1(self):
        # Example from the docstring
        result = self.calculator.apply_operator([1, 2, 3], ['+', '-'])
        self.assertEqual(result, ([1, -1], ['-']))

    def test_apply_operator_2(self):
        # '+' applied to the two numbers at the top of the operand stack: 2 + 3 = 5
        operand_stack, _ = self.calculator.apply_operator([1, 2, 3], ['+'])
        self.assertEqual(operand_stack, [1, 5])

    def test_apply_operator_3(self):
        # '*' applied to the two numbers at the top of the operand stack: 2 * 3 = 6
        operand_stack, _ = self.calculator.apply_operator([1, 2, 3], ['*'])
        self.assertEqual(operand_stack, [1, 6])

    def test_apply_operator_4(self):
        # '/' applied to the two numbers at the top of the operand stack: 8 / 2 = 4
        operand_stack, _ = self.calculator.apply_operator([1, 8, 2], ['/'])
        self.assertEqual(operand_stack, [1, 4])

    def test_apply_operator_5(self):
        # '^' applied to the two numbers at the top of the operand stack: 2 ^ 3 = 8
        operand_stack, _ = self.calculator.apply_operator([2, 3], ['^'])
        self.assertEqual(operand_stack, [8])

class AgentTest_calculate(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()

    def test_calculate_1(self):
        # Example from the docstring: calculate('1+2-3') returns 0.0
        self.assertEqual(self.calculator.calculate('1+2-3'), 0.0)

    def test_calculate_2(self):
        # '*' has a higher priority than '+', so 2+3*4 = 2+12 = 14
        self.assertEqual(self.calculator.calculate('2+3*4'), 14)

    def test_calculate_3(self):
        # '^' has a higher priority than '*', so 2*3^2 = 2*9 = 18
        self.assertEqual(self.calculator.calculate('2*3^2'), 18)

    def test_calculate_4(self):
        # Division of two numbers and multi-digit operands: 10/4 = 2.5
        self.assertEqual(self.calculator.calculate('10/4'), 2.5)

    def test_calculate_5(self):
        # Unsuccessful evaluations return None: division by zero and an invalid token
        self.assertIsNone(self.calculator.calculate('1/0'))
        self.assertIsNone(self.calculator.calculate('2+x'))