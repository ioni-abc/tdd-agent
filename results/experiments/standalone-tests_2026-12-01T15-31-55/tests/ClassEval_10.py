import unittest


import unittest

class AgentTest_clean_non_binary_chars(unittest.TestCase):

    def test_clean_non_binary_chars_1(self):
        bdp = BinaryDataProcessor("01101000daf3e4r01100101011011000110110001101111")
        bdp.clean_non_binary_chars()
        self.assertEqual(bdp.binary_string, '0110100001100101011011000110110001101111')

    def test_clean_non_binary_chars_2(self):
        bdp = BinaryDataProcessor("0110")
        bdp.binary_string = "1 0\n1\t0 2 3 9 x"
        bdp.clean_non_binary_chars()
        self.assertEqual(bdp.binary_string, "1010")

    def test_clean_non_binary_chars_3(self):
        bdp = BinaryDataProcessor("0110")
        bdp.binary_string = "abc xyz 234 !@#"
        bdp.clean_non_binary_chars()
        self.assertEqual(bdp.binary_string, "")

    def test_clean_non_binary_chars_4(self):
        bdp = BinaryDataProcessor("")
        bdp.clean_non_binary_chars()
        self.assertEqual(bdp.binary_string, "")

    def test_clean_non_binary_chars_5(self):
        bdp = BinaryDataProcessor("0110100001100101011011000110110001101111")
        bdp.clean_non_binary_chars()
        self.assertEqual(bdp.binary_string, "0110100001100101011011000110110001101111")

import unittest

class AgentTest_calculate_binary_info(unittest.TestCase):

    def test_calculate_binary_info_1(self):
        bdp = BinaryDataProcessor("0110100001100101011011000110110001101111")
        info = bdp.calculate_binary_info()
        self.assertEqual(set(info.keys()), {'Zeroes', 'Ones', 'Bit length'})
        self.assertAlmostEqual(info['Zeroes'], 0.475)
        self.assertAlmostEqual(info['Ones'], 0.525)
        self.assertEqual(info['Bit length'], 40)

    def test_calculate_binary_info_2(self):
        bdp = BinaryDataProcessor("0000")
        info = bdp.calculate_binary_info()
        self.assertAlmostEqual(info['Zeroes'], 1.0)
        self.assertAlmostEqual(info['Ones'], 0.0)
        self.assertEqual(info['Bit length'], 4)

    def test_calculate_binary_info_3(self):
        bdp = BinaryDataProcessor("1111")
        info = bdp.calculate_binary_info()
        self.assertAlmostEqual(info['Zeroes'], 0.0)
        self.assertAlmostEqual(info['Ones'], 1.0)
        self.assertEqual(info['Bit length'], 4)

    def test_calculate_binary_info_4(self):
        bdp = BinaryDataProcessor("1")
        info = bdp.calculate_binary_info()
        self.assertAlmostEqual(info['Zeroes'], 0.0)
        self.assertAlmostEqual(info['Ones'], 1.0)
        self.assertEqual(info['Bit length'], 1)

    def test_calculate_binary_info_5(self):
        bdp = BinaryDataProcessor("01ab10")
        info = bdp.calculate_binary_info()
        self.assertAlmostEqual(info['Zeroes'], 0.5)
        self.assertAlmostEqual(info['Ones'], 0.5)
        self.assertEqual(info['Bit length'], 4)

import unittest

class AgentTest_convert_to_ascii(unittest.TestCase):

    def test_convert_to_ascii_1(self):
        bdp = BinaryDataProcessor("0110100001100101011011000110110001101111")
        self.assertEqual(bdp.convert_to_ascii(), 'hello')

    def test_convert_to_ascii_2(self):
        bdp = BinaryDataProcessor("01000001")
        self.assertEqual(bdp.convert_to_ascii(), 'A')

    def test_convert_to_ascii_3(self):
        bdp = BinaryDataProcessor("0100100001101001")
        self.assertEqual(bdp.convert_to_ascii(), 'Hi')

    def test_convert_to_ascii_4(self):
        bdp = BinaryDataProcessor("01101000daf3e4r01100101011011000110110001101111")
        self.assertEqual(bdp.convert_to_ascii(), 'hello')

    def test_convert_to_ascii_5(self):
        bdp = BinaryDataProcessor("0010000000110000")
        result = bdp.convert_to_ascii()
        self.assertIsInstance(result, str)
        self.assertEqual(result, ' 0')

import unittest

class AgentTest_convert_to_utf8(unittest.TestCase):

    def test_convert_to_utf8_1(self):
        bdp = BinaryDataProcessor("0110100001100101011011000110110001101111")
        self.assertEqual(bdp.convert_to_utf8(), 'hello')

    def test_convert_to_utf8_2(self):
        bdp = BinaryDataProcessor("01000001")
        result = bdp.convert_to_utf8()
        self.assertIsInstance(result, str)
        self.assertEqual(result, 'A')

    def test_convert_to_utf8_3(self):
        # 'é' (U+00E9) is encoded in UTF-8 as the two bytes 0xC3 0xA9
        bdp = BinaryDataProcessor("1100001110101001")
        self.assertEqual(bdp.convert_to_utf8(), 'é')

    def test_convert_to_utf8_4(self):
        # Non 0/1 characters and whitespace are removed before conversion
        bdp = BinaryDataProcessor("0110 1000 0110 0101 xyz 0110 1100 0110 1100 0110 1111")
        self.assertEqual(bdp.convert_to_utf8(), 'hello')

    def test_convert_to_utf8_5(self):
        # '€' (U+20AC) is encoded in UTF-8 as the three bytes 0xE2 0x82 0xAC
        bdp = BinaryDataProcessor("111000101000001010101100")
        self.assertEqual(bdp.convert_to_utf8(), '€')