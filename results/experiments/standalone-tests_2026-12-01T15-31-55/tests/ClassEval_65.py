import unittest


import unittest

class AgentTest_trans_two(unittest.TestCase):

    def setUp(self):
        self.formatter = NumberWordFormatter()

    def test_trans_two_1(self):
        # Spec example: trans_two("23") -> "TWENTY THREE"
        self.assertEqual(self.formatter.trans_two("23"), "TWENTY THREE")

    def test_trans_two_2(self):
        # "10" maps to the first entry of the tens/teens words: "TEN"
        self.assertEqual(self.formatter.trans_two("10"), "TEN")

    def test_trans_two_3(self):
        # Teen numbers use the dedicated teen words: "11" -> "ELEVEN"
        self.assertEqual(self.formatter.trans_two("11"), "ELEVEN")

    def test_trans_two_4(self):
        # A round tens value with no units digit: "20" -> "TWENTY"
        self.assertEqual(self.formatter.trans_two("20"), "TWENTY")

    def test_trans_two_5(self):
        # Largest two-digit number combines tens and units: "99" -> "NINETY NINE"
        self.assertEqual(self.formatter.trans_two("99"), "NINETY NINE")

import unittest

class AgentTest_trans_three(unittest.TestCase):

    def setUp(self):
        self.formatter = NumberWordFormatter()

    def test_trans_three_1(self):
        # Spec example: trans_three("123") -> "ONE HUNDRED AND TWENTY THREE"
        self.assertEqual(self.formatter.trans_three("123"), "ONE HUNDRED AND TWENTY THREE")

    def test_trans_three_2(self):
        # Largest three-digit number: hundreds word, connector, then a two-digit tail
        self.assertEqual(self.formatter.trans_three("999"), "NINE HUNDRED AND NINETY NINE")

    def test_trans_three_3(self):
        # Teen tail after the hundreds connector: "215" -> "TWO HUNDRED AND FIFTEEN"
        self.assertEqual(self.formatter.trans_three("215"), "TWO HUNDRED AND FIFTEEN")

    def test_trans_three_4(self):
        # Units-only tail after the hundreds connector: "407" -> "FOUR HUNDRED AND SEVEN"
        self.assertEqual(self.formatter.trans_three("407"), "FOUR HUNDRED AND SEVEN")

    def test_trans_three_5(self):
        # Round tens tail: "310" -> "THREE HUNDRED AND TEN"
        self.assertEqual(self.formatter.trans_three("310"), "THREE HUNDRED AND TEN")

import unittest

class AgentTest_parse_more(unittest.TestCase):

    def setUp(self):
        self.formatter = NumberWordFormatter()

    def test_parse_more_1(self):
        # Spec example: parse_more(1) -> "THOUSAND"
        self.assertEqual(self.formatter.parse_more(1), "THOUSAND")

    def test_parse_more_2(self):
        # Index 2 is the million magnitude: "MILLION"
        self.assertEqual(self.formatter.parse_more(2), "MILLION")

    def test_parse_more_3(self):
        # Index 3 is the billion magnitude: "BILLION"
        self.assertEqual(self.formatter.parse_more(3), "BILLION")

    def test_parse_more_4(self):
        # Index 0 has no magnitude word; the first entry of the word list is the empty string
        self.assertEqual(self.formatter.parse_more(0), "")

    def test_parse_more_5(self):
        # The suffix is returned as a string
        self.assertIsInstance(self.formatter.parse_more(2), str)

import unittest

class AgentTest_format_string(unittest.TestCase):

    def setUp(self):
        self.formatter = NumberWordFormatter()

    def test_format_string_1(self):
        # Spec example: format_string("123456") -> the full English words form
        self.assertEqual(
            self.formatter.format_string("123456"),
            "ONE HUNDRED AND TWENTY THREE THOUSAND FOUR HUNDRED AND FIFTY SIX ONLY"
        )

    def test_format_string_2(self):
        # The result is returned as a string
        self.assertIsInstance(self.formatter.format_string("123456"), str)

    def test_format_string_3(self):
        # The words format contains no digit characters
        result = self.formatter.format_string("123456")
        self.assertFalse(any(ch.isdigit() for ch in result))

    def test_format_string_4(self):
        # The spec example output ends with the "ONLY" closing word
        result = self.formatter.format_string("123456")
        self.assertTrue(result.endswith("ONLY"))

    def test_format_string_5(self):
        # A seven-digit value uses the MILLION magnitude word from the spec's magnitude list
        result = self.formatter.format_string("1000000")
        self.assertIn("MILLION", result.split())

import unittest

class AgentTest_format(unittest.TestCase):

    def setUp(self):
        self.formatter = NumberWordFormatter()

    def test_format_1(self):
        # Spec example: format(123456) -> the full English words form
        self.assertEqual(
            self.formatter.format(123456),
            "ONE HUNDRED AND TWENTY THREE THOUSAND FOUR HUNDRED AND FIFTY SIX ONLY"
        )

    def test_format_2(self):
        # The result is returned as a string
        self.assertIsInstance(self.formatter.format(123456), str)

    def test_format_3(self):
        # The words format contains no digit characters
        result = self.formatter.format(123456)
        self.assertFalse(any(ch.isdigit() for ch in result))

    def test_format_4(self):
        # The spec example output ends with the "ONLY" closing word
        result = self.formatter.format(123456)
        self.assertTrue(result.endswith("ONLY"))

    def test_format_5(self):
        # The parameter is documented as int or float, so a float input must be accepted
        # and still produce a string result
        self.assertIsInstance(self.formatter.format(12.5), str)