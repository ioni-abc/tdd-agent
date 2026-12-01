import unittest


import unittest

class AgentTest_generate_primes(unittest.TestCase):

    def test_generate_primes_1(self):
        cs = ChandrasekharSieve(20)
        self.assertEqual(cs.generate_primes(), [2, 3, 5, 7, 11, 13, 17, 19])

    def test_generate_primes_2(self):
        cs = ChandrasekharSieve(7)
        self.assertEqual(cs.generate_primes(), [2, 3, 5, 7])

    def test_generate_primes_3(self):
        cs = ChandrasekharSieve(1)
        self.assertEqual(cs.generate_primes(), [])

    def test_generate_primes_4(self):
        cs = ChandrasekharSieve(50)
        result = cs.generate_primes()
        self.assertIsInstance(result, list)
        self.assertEqual(result, sorted(result))
        self.assertTrue(all(p <= 50 for p in result))

    def test_generate_primes_5(self):
        cs = ChandrasekharSieve(100)
        expected = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
                    53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
        self.assertEqual(cs.generate_primes(), expected)

import unittest

class AgentTest_get_primes(unittest.TestCase):

    def test_get_primes_1(self):
        cs = ChandrasekharSieve(20)
        self.assertEqual(cs.get_primes(), [2, 3, 5, 7, 11, 13, 17, 19])

    def test_get_primes_2(self):
        cs = ChandrasekharSieve(7)
        self.assertEqual(cs.get_primes(), [2, 3, 5, 7])

    def test_get_primes_3(self):
        cs = ChandrasekharSieve(1)
        self.assertEqual(cs.get_primes(), [])

    def test_get_primes_4(self):
        cs = ChandrasekharSieve(100)
        expected = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
                    53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
        self.assertEqual(cs.get_primes(), expected)

    def test_get_primes_5(self):
        cs = ChandrasekharSieve(50)
        result = cs.get_primes()
        self.assertIsInstance(result, list)
        self.assertEqual(result, cs.generate_primes())
        self.assertTrue(all(p <= 50 for p in result))