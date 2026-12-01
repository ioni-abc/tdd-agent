import unittest


import unittest

import datetime

class AgentTest_is_start_with(unittest.TestCase):

    def test_is_start_with_1(self):
        # Spec example: a URI starting with "/api" returns True
        gateway_filter = AccessGatewayFilter()
        self.assertTrue(gateway_filter.is_start_with('/api/data'))

    def test_is_start_with_2(self):
        # Spec: "/login" is one of the checked prefixes, so a URI starting with it returns True
        gateway_filter = AccessGatewayFilter()
        self.assertTrue(gateway_filter.is_start_with('/login'))

    def test_is_start_with_3(self):
        # Spec: the prefix must be at the start of the URI; "/api" appearing later does not count
        gateway_filter = AccessGatewayFilter()
        self.assertFalse(gateway_filter.is_start_with('/home/api'))

    def test_is_start_with_4(self):
        # Spec: only the prefixes "/api" and "/login" are checked; other paths return False
        gateway_filter = AccessGatewayFilter()
        self.assertFalse(gateway_filter.is_start_with('/public/index.html'))

    def test_is_start_with_5(self):
        # Spec: a URI starting with "/login" followed by more path segments still returns True
        gateway_filter = AccessGatewayFilter()
        self.assertTrue(gateway_filter.is_start_with('/login/callback'))

import unittest

import datetime

class AgentTest_get_jwt_user(unittest.TestCase):

    def test_get_jwt_user_1(self):
        # Spec example: a request with a valid JWT returns a dict containing the user information
        gateway_filter = AccessGatewayFilter()
        request = {'headers': {'Authorization': {'user': {'name': 'user1'}, 'jwt': 'user1' + str(datetime.date.today())}}}
        result = gateway_filter.get_jwt_user(request)
        self.assertIsInstance(result, dict)
        self.assertEqual(result['user'], {'name': 'user1'})

    def test_get_jwt_user_2(self):
        # Spec: the returned user information corresponds to the user in the request's Authorization header
        gateway_filter = AccessGatewayFilter()
        request = {'headers': {'Authorization': {'user': {'name': 'user2'}, 'jwt': 'user2' + str(datetime.date.today())}}}
        result = gateway_filter.get_jwt_user(request)
        self.assertIsNotNone(result)
        self.assertEqual(result['user']['name'], 'user2')

    def test_get_jwt_user_3(self):
        # Spec: returns None when the request carries no Authorization header (no valid token)
        gateway_filter = AccessGatewayFilter()
        request = {'headers': {}}
        self.assertIsNone(gateway_filter.get_jwt_user(request))

    def test_get_jwt_user_4(self):
        # Spec: returns None when the Authorization header has no JWT token to validate
        gateway_filter = AccessGatewayFilter()
        request = {'headers': {'Authorization': {'user': {'name': 'user1'}}}}
        self.assertIsNone(gateway_filter.get_jwt_user(request))

    def test_get_jwt_user_5(self):
        # Spec: an empty request contains no token, so the result is None
        gateway_filter = AccessGatewayFilter()
        self.assertIsNone(gateway_filter.get_jwt_user({}))

import unittest

import logging

import datetime

class AgentTest_set_current_user_info_and_log(unittest.TestCase):

    def test_set_current_user_info_and_log_1(self):
        # Spec: returns None (":return: None") for the documented example user
        gateway_filter = AccessGatewayFilter()
        user = {'name': 'user1', 'address': '127.0.0.1'}
        self.assertIsNone(gateway_filter.set_current_user_info_and_log(user))

    def test_set_current_user_info_and_log_2(self):
        # Spec: accepts a user dict and completes without raising an error
        gateway_filter = AccessGatewayFilter()
        user = {'name': 'user2', 'address': '192.168.0.10'}
        try:
            gateway_filter.set_current_user_info_and_log(user)
        except Exception as exc:
            self.fail(f"set_current_user_info_and_log raised {exc!r} unexpectedly")

    def test_set_current_user_info_and_log_3(self):
        # Spec: the method logs the access, so at least one log record is emitted
        gateway_filter = AccessGatewayFilter()
        user = {'name': 'user1', 'address': '127.0.0.1'}
        with self.assertLogs(level=logging.INFO) as cm:
            gateway_filter.set_current_user_info_and_log(user)
        self.assertGreaterEqual(len(cm.output), 1)

    def test_set_current_user_info_and_log_4(self):
        # Spec: each call logs the access, so two separate calls each produce a log record
        gateway_filter = AccessGatewayFilter()
        first_user = {'name': 'user1', 'address': '127.0.0.1'}
        second_user = {'name': 'user2', 'address': '10.0.0.5'}
        with self.assertLogs(level=logging.INFO) as cm_first:
            gateway_filter.set_current_user_info_and_log(first_user)
        with self.assertLogs(level=logging.INFO) as cm_second:
            gateway_filter.set_current_user_info_and_log(second_user)
        self.assertGreaterEqual(len(cm_first.output), 1)
        self.assertGreaterEqual(len(cm_second.output), 1)

    def test_set_current_user_info_and_log_5(self):
        # Spec: returns None for different users on the same filter instance
        gateway_filter = AccessGatewayFilter()
        self.assertIsNone(gateway_filter.set_current_user_info_and_log({'name': 'user1', 'address': '127.0.0.1'}))
        self.assertIsNone(gateway_filter.set_current_user_info_and_log({'name': 'user3', 'address': '127.0.0.2'}))

import datetime

class AgentTest_filter(unittest.TestCase):

    def test_filter_1(self):
        # Spec example: a POST to /login is allowed, so filter returns True
        gateway_filter = AccessGatewayFilter()
        self.assertTrue(gateway_filter.filter({'path': '/login', 'method': 'POST'}))

    def test_filter_2(self):
        # Spec: ":return: bool, True if the request is allowed, False otherwise"
        gateway_filter = AccessGatewayFilter()
        result = gateway_filter.filter({'path': '/login', 'method': 'POST'})
        self.assertIsInstance(result, bool)

    def test_filter_3(self):
        # Spec: the filter is for authentication, so an /api request carrying a valid JWT is allowed
        gateway_filter = AccessGatewayFilter()
        request = {
            'path': '/api/data',
            'method': 'GET',
            'headers': {'Authorization': {'user': {'name': 'user1'}, 'jwt': 'user1' + str(datetime.date.today())}},
        }
        self.assertTrue(gateway_filter.filter(request))

    def test_filter_4(self):
        # Spec: "False otherwise"; an /api request with no Authorization header has no valid token, so it is not allowed
        gateway_filter = AccessGatewayFilter()
        request = {'path': '/api/data', 'method': 'GET', 'headers': {}}
        self.assertFalse(gateway_filter.filter(request))

    def test_filter_5(self):
        # Spec: the same request evaluated repeatedly on one instance gives the same result
        gateway_filter = AccessGatewayFilter()
        request = {'path': '/login', 'method': 'POST'}
        first = gateway_filter.filter(request)
        second = gateway_filter.filter(request)
        self.assertEqual(first, second)