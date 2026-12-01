import unittest


import unittest

class AgentTest_add_user(unittest.TestCase):

    def test_add_user_1(self):
        chat = Chat()
        self.assertTrue(chat.add_user('John'))

    def test_add_user_2(self):
        chat = Chat()
        chat.add_user('John')
        self.assertFalse(chat.add_user('John'))

    def test_add_user_3(self):
        chat = Chat()
        chat.add_user('John')
        self.assertIn('John', chat.users)
        self.assertEqual(chat.users['John'], [])

    def test_add_user_4(self):
        chat = Chat()
        self.assertTrue(chat.add_user('John'))
        self.assertTrue(chat.add_user('Mary'))
        self.assertIn('John', chat.users)
        self.assertIn('Mary', chat.users)

    def test_add_user_5(self):
        chat = Chat()
        chat.users = {'Mary': []}
        self.assertFalse(chat.add_user('Mary'))

import unittest

class AgentTest_remove_user(unittest.TestCase):

    def test_remove_user_1(self):
        chat = Chat()
        chat.users = {'John': []}
        self.assertTrue(chat.remove_user('John'))

    def test_remove_user_2(self):
        chat = Chat()
        chat.users = {'John': []}
        chat.remove_user('John')
        self.assertFalse(chat.remove_user('John'))

    def test_remove_user_3(self):
        chat = Chat()
        chat.users = {'John': []}
        chat.remove_user('John')
        self.assertNotIn('John', chat.users)

    def test_remove_user_4(self):
        chat = Chat()
        chat.users = {'John': []}
        self.assertFalse(chat.remove_user('Mary'))

    def test_remove_user_5(self):
        chat = Chat()
        chat.users = {'John': [], 'Mary': []}
        self.assertTrue(chat.remove_user('John'))
        self.assertIn('Mary', chat.users)

import unittest

class AgentTest_send_message(unittest.TestCase):

    def test_send_message_1(self):
        chat = Chat()
        chat.users = {'John': [], 'Mary': []}
        self.assertTrue(chat.send_message('John', 'Mary', 'Hello'))

    def test_send_message_2(self):
        chat = Chat()
        chat.users = {'John': []}
        self.assertFalse(chat.send_message('John', 'Tom', 'Hello'))

    def test_send_message_3(self):
        chat = Chat()
        chat.users = {'Mary': []}
        self.assertFalse(chat.send_message('John', 'Mary', 'Hello'))

    def test_send_message_4(self):
        chat = Chat()
        chat.users = {'Alice': []}
        self.assertFalse(chat.send_message('John', 'Mary', 'Hello'))

    def test_send_message_5(self):
        chat = Chat()
        chat.add_user('John')
        chat.add_user('Mary')
        chat.remove_user('Mary')
        self.assertFalse(chat.send_message('John', 'Mary', 'Hi'))

import unittest

class AgentTest_get_messages(unittest.TestCase):

    def test_get_messages_1(self):
        chat = Chat()
        chat.users = {'John': [{'sender': 'John', 'receiver': 'Mary', 'message': 'Hello', 'timestamp': '2023-01-01 00:00:00'}]}
        self.assertEqual(
            chat.get_messages('John'),
            [{'sender': 'John', 'receiver': 'Mary', 'message': 'Hello', 'timestamp': '2023-01-01 00:00:00'}]
        )

    def test_get_messages_2(self):
        chat = Chat()
        chat.users = {'John': [
            {'sender': 'John', 'receiver': 'Mary', 'message': 'Hello', 'timestamp': '2023-01-01 00:00:00'},
            {'sender': 'John', 'receiver': 'Tom', 'message': 'Hi there', 'timestamp': '2023-01-02 10:30:00'},
        ]}
        result = chat.get_messages('John')
        self.assertEqual(len(result), 2)
        self.assertIn({'sender': 'John', 'receiver': 'Mary', 'message': 'Hello', 'timestamp': '2023-01-01 00:00:00'}, result)
        self.assertIn({'sender': 'John', 'receiver': 'Tom', 'message': 'Hi there', 'timestamp': '2023-01-02 10:30:00'}, result)

    def test_get_messages_3(self):
        chat = Chat()
        chat.users = {'John': [], 'Mary': []}
        self.assertEqual(chat.get_messages('John'), [])

    def test_get_messages_4(self):
        chat = Chat()
        chat.users = {'John': [{'sender': 'John', 'receiver': 'Mary', 'message': 'Hello', 'timestamp': '2023-01-01 00:00:00'}]}
        self.assertEqual(chat.get_messages('Mary'), [])

    def test_get_messages_5(self):
        chat = Chat()
        chat.users = {'John': [{'sender': 'John', 'receiver': 'Mary', 'message': 'Hello', 'timestamp': '2023-01-01 00:00:00'}]}
        result = chat.get_messages('John')
        self.assertIsInstance(result, list)
        self.assertEqual(len(result), 1)
        self.assertIsInstance(result[0], dict)
        self.assertEqual(set(result[0].keys()), {'sender', 'receiver', 'message', 'timestamp'})