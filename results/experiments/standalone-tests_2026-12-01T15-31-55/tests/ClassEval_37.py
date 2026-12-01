import unittest


import unittest

class AgentTest_caesar_cipher(unittest.TestCase):

    def test_caesar_cipher_1(self):
        e = EncryptionUtils("key")
        self.assertEqual(e.caesar_cipher("abc", 1), "bcd")

    def test_caesar_cipher_2(self):
        e = EncryptionUtils("key")
        self.assertEqual(e.caesar_cipher("hello", 0), "hello")

    def test_caesar_cipher_3(self):
        e = EncryptionUtils("key")
        self.assertEqual(e.caesar_cipher("abc", 3), "def")

    def test_caesar_cipher_4(self):
        e = EncryptionUtils("key")
        self.assertEqual(e.caesar_cipher("", 5), "")

    def test_caesar_cipher_5(self):
        e = EncryptionUtils("key")
        result = e.caesar_cipher("hello", 2)
        self.assertIsInstance(result, str)
        self.assertEqual(result, "jgnnq")

import unittest

import unittest

class AgentTest_vigenere_cipher(unittest.TestCase):

    def test_vigenere_cipher_1(self):
        e = EncryptionUtils("key")
        self.assertEqual(e.vigenere_cipher("abc"), "kfa")

    def test_vigenere_cipher_2(self):
        e = EncryptionUtils("key")
        self.assertEqual(e.vigenere_cipher("abcd"), "kfan")

    def test_vigenere_cipher_3(self):
        e = EncryptionUtils("b")
        self.assertEqual(e.vigenere_cipher("abc"), "bcd")

    def test_vigenere_cipher_4(self):
        e = EncryptionUtils("a")
        self.assertEqual(e.vigenere_cipher("hello"), "hello")

    def test_vigenere_cipher_5(self):
        e = EncryptionUtils("key")
        result = e.vigenere_cipher("xyz")
        self.assertIsInstance(result, str)
        self.assertEqual(result, "hcx")

import unittest

class AgentTest_rail_fence_cipher(unittest.TestCase):

    def test_rail_fence_cipher_1(self):
        e = EncryptionUtils("key")
        self.assertEqual(e.rail_fence_cipher("abc", 2), "acb")

    def test_rail_fence_cipher_2(self):
        e = EncryptionUtils("key")
        self.assertEqual(e.rail_fence_cipher("abcdef", 3), "aebdfc")

    def test_rail_fence_cipher_3(self):
        e = EncryptionUtils("key")
        self.assertEqual(e.rail_fence_cipher("abcdef", 2), "acebdf")

    def test_rail_fence_cipher_4(self):
        e = EncryptionUtils("key")
        self.assertEqual(e.rail_fence_cipher("", 2), "")

    def test_rail_fence_cipher_5(self):
        e = EncryptionUtils("key")
        result = e.rail_fence_cipher("HELLO", 2)
        self.assertIsInstance(result, str)
        self.assertEqual(result, "HLOEL")