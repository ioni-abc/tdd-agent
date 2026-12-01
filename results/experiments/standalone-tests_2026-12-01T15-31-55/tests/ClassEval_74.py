import unittest


import unittest

class AgentTest_add_white_list(unittest.TestCase):

    def test_add_white_list_1(self):
        server = Server()
        result = server.add_white_list(88)
        self.assertEqual(result, [88])

    def test_add_white_list_2(self):
        server = Server()
        server.add_white_list(88)
        result = server.add_white_list(66)
        self.assertCountEqual(result, [88, 66])
        self.assertEqual(len(result), 2)

    def test_add_white_list_3(self):
        server = Server()
        server.add_white_list(88)
        result = server.add_white_list(88)
        self.assertIs(result, False)

    def test_add_white_list_4(self):
        server = Server()
        server.add_white_list(88)
        server.add_white_list(88)
        self.assertEqual(server.white_list, [88])

    def test_add_white_list_5(self):
        server = Server()
        server.add_white_list(88)
        server.add_white_list(66)
        result = server.add_white_list(66)
        self.assertIs(result, False)
        self.assertCountEqual(server.white_list, [88, 66])

import unittest

class AgentTest_del_white_list(unittest.TestCase):

    def test_del_white_list_1(self):
        server = Server()
        server.add_white_list(88)
        result = server.del_white_list(88)
        self.assertEqual(result, [])

    def test_del_white_list_2(self):
        server = Server()
        server.add_white_list(88)
        server.add_white_list(66)
        result = server.del_white_list(88)
        self.assertEqual(result, [66])
        self.assertEqual(server.white_list, [66])

    def test_del_white_list_3(self):
        server = Server()
        result = server.del_white_list(88)
        self.assertIs(result, False)

    def test_del_white_list_4(self):
        server = Server()
        server.add_white_list(88)
        result = server.del_white_list(66)
        self.assertIs(result, False)
        self.assertEqual(server.white_list, [88])

    def test_del_white_list_5(self):
        server = Server()
        server.add_white_list(88)
        server.del_white_list(88)
        result = server.del_white_list(88)
        self.assertIs(result, False)
        self.assertEqual(server.white_list, [])

import unittest

class AgentTest_recv(unittest.TestCase):

    def test_recv_1(self):
        server = Server()
        server.add_white_list(88)
        result = server.recv({"addr": 88, "content": "abc"})
        self.assertEqual(result, "abc")

    def test_recv_2(self):
        server = Server()
        server.add_white_list(88)
        result = server.recv({"addr": 66, "content": "abc"})
        self.assertIs(result, False)

    def test_recv_3(self):
        server = Server()
        result = server.recv({"addr": 88, "content": "abc"})
        self.assertIs(result, False)

    def test_recv_4(self):
        server = Server()
        server.add_white_list(88)
        server.del_white_list(88)
        result = server.recv({"addr": 88, "content": "abc"})
        self.assertIs(result, False)

    def test_recv_5(self):
        server = Server()
        server.add_white_list(88)
        server.add_white_list(66)
        result = server.recv({"addr": 66, "content": "XYZ"})
        self.assertEqual(result, "XYZ")

class AgentTest_send(unittest.TestCase):

    def test_send_1(self):
        server = Server()
        result = server.send({"addr": 66, "content": "ABC"})
        self.assertIsNone(result)

    def test_send_2(self):
        server = Server()
        server.send({"addr": 66, "content": "ABC"})
        self.assertEqual(server.send_struct, {"addr": 66, "content": "ABC"})

    def test_send_3(self):
        server = Server()
        server.send({"addr": 66, "content": "ABC"})
        result = server.show("send")
        self.assertEqual(result, {"addr": 66, "content": "ABC"})

    def test_send_4(self):
        server = Server()
        server.send({"addr": 66, "content": "ABC"})
        server.send({"addr": 88, "content": "XYZ"})
        self.assertEqual(server.send_struct, {"addr": 88, "content": "XYZ"})

    def test_send_5(self):
        server = Server()
        self.assertEqual(server.send_struct, {})
        server.send({"addr": 66, "content": "ABC"})
        self.assertNotEqual(server.send_struct, {})
        self.assertEqual(server.send_struct["addr"], 66)
        self.assertEqual(server.send_struct["content"], "ABC")

import unittest

class AgentTest_show(unittest.TestCase):

    def test_show_1(self):
        server = Server()
        server.send({"addr": 66, "content": "ABC"})
        result = server.show("send")
        self.assertEqual(result, {"addr": 66, "content": "ABC"})

    def test_show_2(self):
        server = Server()
        server.send({"addr": 66, "content": "ABC"})
        server.send({"addr": 88, "content": "XYZ"})
        result = server.show("send")
        self.assertEqual(result, {"addr": 88, "content": "XYZ"})

    def test_show_3(self):
        server = Server()
        result = server.show("receive")
        self.assertEqual(result, {})

    def test_show_4(self):
        server = Server()
        server.send({"addr": 66, "content": "ABC"})
        result = server.show("unknown")
        self.assertIs(result, False)

    def test_show_5(self):
        server = Server()
        result = server.show("send")
        self.assertEqual(result, {})