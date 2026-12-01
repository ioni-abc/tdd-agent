import unittest


import unittest

class AgentTest_text2int(unittest.TestCase):

    def setUp(self):
        self.w2n = Words2Numbers()

    def test_text2int_1(self):
        # Example given in the text2int docstring
        self.assertEqual(self.w2n.text2int("thirty-two"), "32")

    def test_text2int_2(self):
        # Base unit word converts to its digit string
        self.assertEqual(self.w2n.text2int("zero"), "0")

    def test_text2int_3(self):
        # Teen word from the units list
        self.assertEqual(self.w2n.text2int("nineteen"), "19")

    def test_text2int_4(self):
        # Tens word on its own
        self.assertEqual(self.w2n.text2int("forty"), "40")

    def test_text2int_5(self):
        # Hundreds scale combined with a unit and the "and" connector
        self.assertEqual(self.w2n.text2int("one hundred and five"), "105")

import unittest

class AgentTest_is_valid_input(unittest.TestCase):

    def setUp(self):
        self.w2n = Words2Numbers()

    def test_is_valid_input_1(self):
        # Example given in the is_valid_input docstring
        self.assertFalse(self.w2n.is_valid_input("thirty-two"))

    def test_is_valid_input_2(self):
        # Multi-word number using only valid number words and the "and" connector
        self.assertTrue(self.w2n.is_valid_input("one hundred and five"))

    def test_is_valid_input_3(self):
        # A single base unit word is a valid number word
        self.assertTrue(self.w2n.is_valid_input("zero"))

    def test_is_valid_input_4(self):
        # A word that is not a number word at all is invalid
        self.assertFalse(self.w2n.is_valid_input("banana"))

    def test_is_valid_input_5(self):
        # Valid number words mixed with a non-number word make the input invalid
        self.assertFalse(self.w2n.is_valid_input("one hundred apples"))