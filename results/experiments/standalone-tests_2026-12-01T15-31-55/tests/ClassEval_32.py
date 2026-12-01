import unittest


import unittest

class AgentTest_caesar_decipher(unittest.TestCase):

    def test_caesar_decipher_1(self):
        d = DecryptionUtils('key')
        self.assertEqual(d.caesar_decipher('ifmmp', 1), 'hello')

    def test_caesar_decipher_2(self):
        d = DecryptionUtils('key')
        self.assertEqual(d.caesar_decipher('khoor', 3), 'hello')

    def test_caesar_decipher_3(self):
        d = DecryptionUtils('key')
        self.assertEqual(d.caesar_decipher('abc', 0), 'abc')

    def test_caesar_decipher_4(self):
        d = DecryptionUtils('key')
        self.assertEqual(d.caesar_decipher('abc', 1), 'zab')

    def test_caesar_decipher_5(self):
        d = DecryptionUtils('key')
        self.assertEqual(d.caesar_decipher('IFMMP', 1), 'HELLO')

import unittest

class AgentTest_vigenere_decipher(unittest.TestCase):

    def test_vigenere_decipher_1(self):
        d = DecryptionUtils('key')
        self.assertEqual(d.vigenere_decipher('ifmmp'), 'ybocl')

    def test_vigenere_decipher_2(self):
        d = DecryptionUtils('a')
        self.assertEqual(d.vigenere_decipher('abc'), 'abc')

    def test_vigenere_decipher_3(self):
        d = DecryptionUtils('b')
        self.assertEqual(d.vigenere_decipher('bcd'), 'abc')

    def test_vigenere_decipher_4(self):
        d = DecryptionUtils('ab')
        self.assertEqual(d.vigenere_decipher('zzzz'), 'zyzy')

    def test_vigenere_decipher_5(self):
        d = DecryptionUtils('key')
        self.assertEqual(d.vigenere_decipher('ybocl'), 'oxqsh')

import unittest

class AgentTest_rail_fence_decipher(unittest.TestCase):

    def test_rail_fence_decipher_1(self):
        d = DecryptionUtils('key')
        self.assertEqual(d.rail_fence_decipher('Hoo!el,Wrdl l', 3), 'Hello, World!')

    def test_rail_fence_decipher_2(self):
        d = DecryptionUtils('key')
        self.assertEqual(d.rail_fence_decipher('AEBDFCG', 3), 'ABCDEFG')

    def test_rail_fence_decipher_3(self):
        d = DecryptionUtils('key')
        self.assertEqual(d.rail_fence_decipher('HLOEL', 2), 'HELLO')

    def test_rail_fence_decipher_4(self):
        d = DecryptionUtils('key')
        self.assertEqual(d.rail_fence_decipher('AGBFHCEIDJ', 4), 'ABCDEFGHIJ')

    def test_rail_fence_decipher_5(self):
        d = DecryptionUtils('key')
        self.assertEqual(d.rail_fence_decipher('AEIBDFHJLCGK', 3), 'ABCDEFGHIJKL')