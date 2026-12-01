import unittest


import unittest

class AgentTest_convert(unittest.TestCase):

    def setUp(self):
        self.cc = CurrencyConverter()

    def test_convert_1(self):
        # Example from the convert docstring: 64 CNY -> USD is 10.0
        result = self.cc.convert(64, 'CNY', 'USD')
        self.assertAlmostEqual(result, 10.0)

    def test_convert_2(self):
        # Converting to the same currency returns the same amount
        result = self.cc.convert(100, 'USD', 'USD')
        self.assertAlmostEqual(result, 100.0)

    def test_convert_3(self):
        # Rates are quoted against USD: 1 USD = 0.85 EUR, so 100 USD = 85 EUR
        result = self.cc.convert(100, 'USD', 'EUR')
        self.assertAlmostEqual(result, 85.0)

    def test_convert_4(self):
        # Cross-currency conversion via USD: 85 EUR -> GBP = 85 / 0.85 * 0.72 = 72.0
        result = self.cc.convert(85, 'EUR', 'GBP')
        self.assertAlmostEqual(result, 72.0)

    def test_convert_5(self):
        # The converted value is a float, per the :return: specification
        result = self.cc.convert(10, 'USD', 'JPY')
        self.assertIsInstance(result, float)
        self.assertAlmostEqual(result, 1101.5)

import unittest

class AgentTest_get_supported_currencies(unittest.TestCase):

    def setUp(self):
        self.cc = CurrencyConverter()

    def test_get_supported_currencies_1(self):
        # Example from the get_supported_currencies docstring
        result = self.cc.get_supported_currencies()
        self.assertEqual(result, ['USD', 'EUR', 'GBP', 'JPY', 'CAD', 'AUD', 'CNY'])

    def test_get_supported_currencies_2(self):
        # The :return: specification says a list is returned
        result = self.cc.get_supported_currencies()
        self.assertIsInstance(result, list)

    def test_get_supported_currencies_3(self):
        # Currency types are codes, so every entry should be a string
        result = self.cc.get_supported_currencies()
        self.assertTrue(len(result) > 0)
        for currency in result:
            self.assertIsInstance(currency, str)

    def test_get_supported_currencies_4(self):
        # A currency added with add_currency_rate becomes a supported currency type
        self.cc.add_currency_rate('KRW', 1308.84)
        result = self.cc.get_supported_currencies()
        self.assertIn('KRW', result)

    def test_get_supported_currencies_5(self):
        # Adding a currency already in the support list returns False and
        # must not create a duplicate entry in the supported list
        result = self.cc.add_currency_rate('EUR', 0.9)
        self.assertFalse(result)
        supported = self.cc.get_supported_currencies()
        self.assertEqual(supported.count('EUR'), 1)
        self.assertEqual(len(supported), 7)

import unittest

class AgentTest_add_currency_rate(unittest.TestCase):

    def setUp(self):
        self.cc = CurrencyConverter()

    def test_add_currency_rate_1(self):
        # Successful addition returns None, per the :return: specification
        result = self.cc.add_currency_rate('KRW', 1308.84)
        self.assertIsNone(result)

    def test_add_currency_rate_2(self):
        # Docstring example: after adding KRW with rate 1308.84, self.rates['KRW'] is 1308.84
        self.cc.add_currency_rate('KRW', 1308.84)
        self.assertIn('KRW', self.cc.rates)
        self.assertAlmostEqual(self.cc.rates['KRW'], 1308.84)

    def test_add_currency_rate_3(self):
        # A currency already in the support list returns False
        result = self.cc.add_currency_rate('CNY', 7.0)
        self.assertFalse(result)

    def test_add_currency_rate_4(self):
        # A newly added currency can be used in conversion; rates are quoted against USD,
        # so 100 USD = 100 * 1308.84 KRW = 130884 KRW
        self.cc.add_currency_rate('KRW', 1308.84)
        result = self.cc.convert(100, 'USD', 'KRW')
        self.assertAlmostEqual(result, 130884.0)

    def test_add_currency_rate_5(self):
        # Several distinct new currencies can be added, each returning None,
        # and each newly added currency converts back to USD correctly
        self.assertIsNone(self.cc.add_currency_rate('KRW', 1308.84))
        self.assertIsNone(self.cc.add_currency_rate('INR', 74.5))
        self.assertAlmostEqual(self.cc.convert(1308.84, 'KRW', 'USD'), 1.0)
        self.assertAlmostEqual(self.cc.convert(74.5, 'INR', 'USD'), 1.0)

import unittest

class AgentTest_update_currency_rate(unittest.TestCase):

    def setUp(self):
        self.cc = CurrencyConverter()

    def test_update_currency_rate_1(self):
        # Successful update returns None, per the :return: specification
        result = self.cc.update_currency_rate('CNY', 7.18)
        self.assertIsNone(result)

    def test_update_currency_rate_2(self):
        # Docstring example: after updating CNY to 7.18, self.rates['CNY'] is 7.18
        self.cc.update_currency_rate('CNY', 7.18)
        self.assertIn('CNY', self.cc.rates)
        self.assertAlmostEqual(self.cc.rates['CNY'], 7.18)

    def test_update_currency_rate_3(self):
        # Updating a currency that is not in the support list is unsuccessful and returns False;
        # it must not add the currency to the supported list
        result = self.cc.update_currency_rate('XYZ', 3.5)
        self.assertFalse(result)
        self.assertNotIn('XYZ', self.cc.rates)
        supported = self.cc.get_supported_currencies()
        self.assertNotIn('XYZ', supported)
        self.assertEqual(len(supported), 7)

    def test_update_currency_rate_4(self):
        # Rates are quoted against USD, so after updating CNY to 7.18,
        # 100 USD = 100 * 7.18 CNY = 718 CNY
        self.cc.update_currency_rate('CNY', 7.18)
        result = self.cc.convert(100, 'USD', 'CNY')
        self.assertAlmostEqual(result, 718.0)

    def test_update_currency_rate_5(self):
        # Updating one currency leaves the rates of other currencies unchanged
        # and does not change the supported currency list
        before = self.cc.get_supported_currencies()
        self.cc.update_currency_rate('CNY', 7.18)
        self.assertAlmostEqual(self.cc.rates['EUR'], 0.85)
        self.assertAlmostEqual(self.cc.rates['USD'], 1.0)
        self.assertEqual(self.cc.get_supported_currencies(), before)