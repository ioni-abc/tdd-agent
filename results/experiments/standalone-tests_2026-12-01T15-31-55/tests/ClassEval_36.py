import unittest


import unittest

from datetime import datetime

class AgentTest_fetch(unittest.TestCase):

    def test_fetch_1(self):
        sender = EmailClient('sender@example.com', 100)
        receiver = EmailClient('receiver@example.com', 50)
        receiver.inbox = [{'sender': 'sender@example.com', 'receiver': 'receiver@example.com', 'content': 'Hello', 'size': 10, 'time': '2023-07-13 11:36:40', 'state': 'unread'}]
        result = receiver.fetch()
        self.assertEqual(result, {'sender': 'sender@example.com', 'receiver': 'receiver@example.com', 'content': 'Hello', 'size': 10, 'time': '2023-07-13 11:36:40', 'state': 'read'})

    def test_fetch_2(self):
        receiver = EmailClient('receiver@example.com', 50)
        receiver.inbox = [{'sender': 'sender@example.com', 'receiver': 'receiver@example.com', 'content': 'Hello', 'size': 10, 'time': '2023-07-13 11:36:40', 'state': 'unread'}]
        receiver.fetch()
        self.assertEqual(receiver.inbox[0]['state'], 'read')

    def test_fetch_3(self):
        receiver = EmailClient('receiver@example.com', 50)
        first = {'sender': 'a@example.com', 'receiver': 'receiver@example.com', 'content': 'First', 'size': 5, 'time': '2023-07-13 10:00:00', 'state': 'unread'}
        second = {'sender': 'b@example.com', 'receiver': 'receiver@example.com', 'content': 'Second', 'size': 7, 'time': '2023-07-13 10:05:00', 'state': 'unread'}
        receiver.inbox = [first, second]
        result = receiver.fetch()
        self.assertEqual(result['content'], 'First')
        self.assertEqual(result['state'], 'read')
        self.assertEqual(receiver.inbox[1]['state'], 'unread')

    def test_fetch_4(self):
        receiver = EmailClient('receiver@example.com', 50)
        read_mail = {'sender': 'a@example.com', 'receiver': 'receiver@example.com', 'content': 'Old', 'size': 5, 'time': '2023-07-13 09:00:00', 'state': 'read'}
        unread_mail = {'sender': 'b@example.com', 'receiver': 'receiver@example.com', 'content': 'New', 'size': 7, 'time': '2023-07-13 10:00:00', 'state': 'unread'}
        receiver.inbox = [read_mail, unread_mail]
        result = receiver.fetch()
        self.assertEqual(result['content'], 'New')
        self.assertEqual(result['state'], 'read')

    def test_fetch_5(self):
        receiver = EmailClient('receiver@example.com', 50)
        receiver.inbox = [
            {'sender': 'a@example.com', 'receiver': 'receiver@example.com', 'content': 'One', 'size': 5, 'time': '2023-07-13 10:00:00', 'state': 'unread'},
            {'sender': 'b@example.com', 'receiver': 'receiver@example.com', 'content': 'Two', 'size': 6, 'time': '2023-07-13 10:01:00', 'state': 'unread'},
        ]
        first_result = receiver.fetch()
        second_result = receiver.fetch()
        self.assertEqual(first_result['content'], 'One')
        self.assertEqual(second_result['content'], 'Two')
        self.assertEqual(second_result['state'], 'read')

class AgentTest_get_occupied_size(unittest.TestCase):

    def test_get_occupied_size_1(self):
        receiver = EmailClient('receiver@example.com', 50)
        receiver.inbox = []
        self.assertEqual(receiver.get_occupied_size(), 0)

    def test_get_occupied_size_2(self):
        sender = EmailClient('sender@example.com', 100)
        receiver = EmailClient('receiver@example.com', 50)
        receiver.inbox = [{'sender': 'sender@example.com', 'receiver': 'receiver@example.com', 'content': 'Hello', 'size': 10, 'time': '2023-07-13 11:36:40', 'state': 'unread'}]
        self.assertEqual(receiver.get_occupied_size(), 10)

    def test_get_occupied_size_3(self):
        receiver = EmailClient('receiver@example.com', 50)
        receiver.inbox = [
            {'sender': 'a@example.com', 'receiver': 'receiver@example.com', 'content': 'One', 'size': 5, 'time': '2023-07-13 10:00:00', 'state': 'unread'},
            {'sender': 'b@example.com', 'receiver': 'receiver@example.com', 'content': 'Two', 'size': 7, 'time': '2023-07-13 10:01:00', 'state': 'unread'},
            {'sender': 'c@example.com', 'receiver': 'receiver@example.com', 'content': 'Three', 'size': 3, 'time': '2023-07-13 10:02:00', 'state': 'unread'},
        ]
        self.assertEqual(receiver.get_occupied_size(), 15)

    def test_get_occupied_size_4(self):
        receiver = EmailClient('receiver@example.com', 50)
        receiver.inbox = [
            {'sender': 'a@example.com', 'receiver': 'receiver@example.com', 'content': 'A', 'size': 2.5, 'time': '2023-07-13 10:00:00', 'state': 'unread'},
            {'sender': 'b@example.com', 'receiver': 'receiver@example.com', 'content': 'B', 'size': 4.25, 'time': '2023-07-13 10:01:00', 'state': 'unread'},
        ]
        self.assertAlmostEqual(receiver.get_occupied_size(), 6.75)

    def test_get_occupied_size_5(self):
        receiver = EmailClient('receiver@example.com', 50)
        receiver.inbox = [
            {'sender': 'a@example.com', 'receiver': 'receiver@example.com', 'content': 'Old', 'size': 6, 'time': '2023-07-13 09:00:00', 'state': 'read'},
            {'sender': 'b@example.com', 'receiver': 'receiver@example.com', 'content': 'New', 'size': 9, 'time': '2023-07-13 10:00:00', 'state': 'unread'},
        ]
        self.assertEqual(receiver.get_occupied_size(), 15)
        self.assertEqual(len(receiver.inbox), 2)

import unittest

import unittest

from datetime import datetime

class AgentTest_is_full_with_one_more_email(unittest.TestCase):

    def test_is_full_with_one_more_email_1(self):
        sender = EmailClient('sender@example.com', 100)
        receiver = EmailClient('receiver@example.com', 50)
        self.assertFalse(receiver.is_full_with_one_more_email(10))

    def test_is_full_with_one_more_email_2(self):
        receiver = EmailClient('receiver@example.com', 50)
        receiver.inbox = [
            {'sender': 'a@example.com', 'receiver': 'receiver@example.com', 'content': 'Big', 'size': 45, 'time': '2023-07-13 10:00:00', 'state': 'unread'},
        ]
        self.assertTrue(receiver.is_full_with_one_more_email(10))

    def test_is_full_with_one_more_email_3(self):
        receiver = EmailClient('receiver@example.com', 50)
        receiver.inbox = [
            {'sender': 'a@example.com', 'receiver': 'receiver@example.com', 'content': 'One', 'size': 10, 'time': '2023-07-13 10:00:00', 'state': 'unread'},
            {'sender': 'b@example.com', 'receiver': 'receiver@example.com', 'content': 'Two', 'size': 20, 'time': '2023-07-13 10:01:00', 'state': 'read'},
        ]
        self.assertFalse(receiver.is_full_with_one_more_email(10))

    def test_is_full_with_one_more_email_4(self):
        receiver = EmailClient('receiver@example.com', 10)
        receiver.inbox = [
            {'sender': 'a@example.com', 'receiver': 'receiver@example.com', 'content': 'A', 'size': 9.5, 'time': '2023-07-13 10:00:00', 'state': 'unread'},
        ]
        self.assertTrue(receiver.is_full_with_one_more_email(1))

    def test_is_full_with_one_more_email_5(self):
        receiver = EmailClient('receiver@example.com', 20)
        receiver.inbox = [
            {'sender': 'a@example.com', 'receiver': 'receiver@example.com', 'content': 'Old', 'size': 6, 'time': '2023-07-13 09:00:00', 'state': 'read'},
            {'sender': 'b@example.com', 'receiver': 'receiver@example.com', 'content': 'New', 'size': 9, 'time': '2023-07-13 10:00:00', 'state': 'unread'},
        ]
        self.assertTrue(receiver.is_full_with_one_more_email(10))

import unittest

class AgentTest_clear_inbox(unittest.TestCase):

    def test_clear_inbox_1(self):
        receiver = EmailClient('receiver@example.com', 50)
        receiver.inbox = [{'size': 10}, {'size': 20}, {'size': 15}]
        result = receiver.clear_inbox(30)
        self.assertIsNone(result)
        self.assertEqual(receiver.inbox, [{'size': 15}])

    def test_clear_inbox_2(self):
        receiver = EmailClient('receiver@example.com', 50)
        receiver.inbox = [
            {'sender': 'a@example.com', 'receiver': 'receiver@example.com', 'content': 'One', 'size': 5, 'time': '2023-07-13 10:00:00', 'state': 'unread'},
            {'sender': 'b@example.com', 'receiver': 'receiver@example.com', 'content': 'Two', 'size': 5, 'time': '2023-07-13 10:01:00', 'state': 'read'},
        ]
        original = list(receiver.inbox)
        receiver.clear_inbox(5)
        self.assertEqual(receiver.inbox, original)

    def test_clear_inbox_3(self):
        receiver = EmailClient('receiver@example.com', 50)
        receiver.inbox = []
        receiver.clear_inbox(10)
        self.assertEqual(receiver.inbox, [])

    def test_clear_inbox_4(self):
        receiver = EmailClient('receiver@example.com', 50)
        first = {'sender': 'a@example.com', 'receiver': 'receiver@example.com', 'content': 'First', 'size': 20, 'time': '2023-07-13 10:00:00', 'state': 'read'}
        second = {'sender': 'b@example.com', 'receiver': 'receiver@example.com', 'content': 'Second', 'size': 20, 'time': '2023-07-13 10:05:00', 'state': 'unread'}
        receiver.inbox = [first, second]
        receiver.clear_inbox(15)
        self.assertEqual(len(receiver.inbox), 1)
        self.assertEqual(receiver.inbox[0]['content'], 'Second')

    def test_clear_inbox_5(self):
        receiver = EmailClient('receiver@example.com', 50)
        receiver.inbox = [{'size': 10}, {'size': 20}]
        receiver.clear_inbox(45)
        self.assertEqual(receiver.inbox, [])

import unittest

from datetime import datetime

class AgentTest_send_to(unittest.TestCase):

    def test_send_to_1(self):
        sender = EmailClient('sender@example.com', 100)
        receiver = EmailClient('receiver@example.com', 50)
        result = sender.send_to(receiver, 'Hello', 10)
        self.assertTrue(result)
        self.assertEqual(len(receiver.inbox), 1)
        email = receiver.inbox[0]
        self.assertEqual(email['sender'], 'sender@example.com')
        self.assertEqual(email['receiver'], 'receiver@example.com')
        self.assertEqual(email['content'], 'Hello')
        self.assertEqual(email['size'], 10)
        self.assertEqual(email['state'], 'unread')
        self.assertIsInstance(email['time'], str)
        datetime.strptime(email['time'], '%Y-%m-%d %H:%M:%S')

    def test_send_to_2(self):
        sender = EmailClient('sender@example.com', 100)
        receiver = EmailClient('receiver@example.com', 50)
        receiver.inbox = [
            {'sender': 'a@example.com', 'receiver': 'receiver@example.com', 'content': 'Big', 'size': 45, 'time': '2023-07-13 10:00:00', 'state': 'unread'},
        ]
        original = list(receiver.inbox)
        result = sender.send_to(receiver, 'Too big', 10)
        self.assertFalse(result)
        self.assertEqual(receiver.inbox, original)

    def test_send_to_3(self):
        sender = EmailClient('sender@example.com', 100)
        receiver = EmailClient('receiver@example.com', 50)
        self.assertTrue(sender.send_to(receiver, 'First', 5))
        self.assertTrue(sender.send_to(receiver, 'Second', 7))
        self.assertEqual(len(receiver.inbox), 2)
        self.assertEqual(receiver.inbox[0]['content'], 'First')
        self.assertEqual(receiver.inbox[1]['content'], 'Second')
        self.assertEqual(receiver.inbox[0]['state'], 'unread')
        self.assertEqual(receiver.inbox[1]['state'], 'unread')

    def test_send_to_4(self):
        sender = EmailClient('sender@example.com', 100)
        receiver = EmailClient('receiver@example.com', 50)
        receiver.inbox = [
            {'sender': 'a@example.com', 'receiver': 'receiver@example.com', 'content': 'One', 'size': 10, 'time': '2023-07-13 10:00:00', 'state': 'unread'},
            {'sender': 'b@example.com', 'receiver': 'receiver@example.com', 'content': 'Two', 'size': 20, 'time': '2023-07-13 10:01:00', 'state': 'read'},
        ]
        result = sender.send_to(receiver, 'Three', 10)
        self.assertTrue(result)
        self.assertEqual(len(receiver.inbox), 3)
        self.assertEqual(receiver.inbox[2]['content'], 'Three')
        self.assertEqual(receiver.inbox[2]['state'], 'unread')

    def test_send_to_5(self):
        sender = EmailClient('sender@example.com', 100)
        receiver = EmailClient('receiver@example.com', 50)
        result = sender.send_to(receiver, 'Fractional', 2.5)
        self.assertTrue(result)
        self.assertEqual(len(receiver.inbox), 1)
        self.assertEqual(receiver.inbox[0]['size'], 2.5)
        self.assertEqual(receiver.inbox[0]['content'], 'Fractional')
        self.assertEqual(receiver.inbox[0]['sender'], sender.addr)
        self.assertEqual(receiver.inbox[0]['receiver'], receiver.addr)