import unittest


import unittest

class AgentTest_is_valid_ipv4(unittest.TestCase):

    def test_is_valid_ipv4_1(self):
        self.assertTrue(IpUtil.is_valid_ipv4('192.168.0.123'))

    def test_is_valid_ipv4_2(self):
        self.assertFalse(IpUtil.is_valid_ipv4('256.0.0.0'))

    def test_is_valid_ipv4_3(self):
        self.assertTrue(IpUtil.is_valid_ipv4('110.242.68.3'))

    def test_is_valid_ipv4_4(self):
        self.assertFalse(IpUtil.is_valid_ipv4('2001:0db8:85a3:0000:0000:8a2e:0370:7334'))

    def test_is_valid_ipv4_5(self):
        self.assertTrue(IpUtil.is_valid_ipv4('255.255.255.255'))

import unittest

class AgentTest_is_valid_ipv6(unittest.TestCase):

    def test_is_valid_ipv6_1(self):
        self.assertTrue(IpUtil.is_valid_ipv6('2001:0db8:85a3:0000:0000:8a2e:0370:7334'))

    def test_is_valid_ipv6_2(self):
        self.assertFalse(IpUtil.is_valid_ipv6('2001:0db8:85a3:::8a2e:0370:7334'))

    def test_is_valid_ipv6_3(self):
        self.assertFalse(IpUtil.is_valid_ipv6('192.168.0.123'))

    def test_is_valid_ipv6_4(self):
        self.assertFalse(IpUtil.is_valid_ipv6(''))

    def test_is_valid_ipv6_5(self):
        self.assertFalse(IpUtil.is_valid_ipv6('2001:0db8:85a3:0000:0000:8a2e:0370:733g'))

import socket

class AgentTest_get_hostname(unittest.TestCase):

    def test_get_hostname_1(self):
        self.assertEqual(IpUtil.get_hostname('110.242.68.3'), 'www.baidu.com')

    def test_get_hostname_2(self):
        self.assertIsInstance(IpUtil.get_hostname('110.242.68.3'), str)

    def test_get_hostname_3(self):
        self.assertIsInstance(IpUtil.get_hostname('10.0.0.1'), str)

    def test_get_hostname_4(self):
        hostname = IpUtil.get_hostname('110.242.68.3')
        self.assertTrue(len(hostname) > 0)

    def test_get_hostname_5(self):
        try:
            expected = socket.gethostbyaddr('110.242.68.3')[0]
        except socket.herror:
            self.skipTest('Reverse DNS lookup unavailable')
        self.assertEqual(IpUtil.get_hostname('110.242.68.3'), expected)