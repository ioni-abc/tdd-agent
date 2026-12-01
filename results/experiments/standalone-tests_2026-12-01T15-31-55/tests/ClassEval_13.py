import unittest


import unittest

class AgentTest_add_book(unittest.TestCase):

    def test_add_book_1(self):
        bm = BookManagement()
        bm.add_book("book1")
        self.assertEqual(bm.view_inventory(), {"book1": 1})

    def test_add_book_2(self):
        bm = BookManagement()
        bm.add_book("book1", 5)
        self.assertEqual(bm.view_book_quantity("book1"), 5)
        self.assertEqual(bm.view_inventory(), {"book1": 5})

    def test_add_book_3(self):
        bm = BookManagement()
        bm.add_book("book1", 1)
        bm.add_book("book2", 1)
        self.assertEqual(bm.view_inventory(), {"book1": 1, "book2": 1})

    def test_add_book_4(self):
        bm = BookManagement()
        bm.add_book("book2", 1)
        bm.add_book("book1", 1)
        bm.add_book("book3", 1)
        self.assertEqual(list(bm.view_inventory().keys()), ["book1", "book2", "book3"])

    def test_add_book_5(self):
        bm = BookManagement()
        bm.add_book("book1", 2)
        self.assertEqual(bm.view_book_quantity("book1"), 2)
        self.assertEqual(bm.view_book_quantity("book3"), 0)

class AgentTest_remove_book(unittest.TestCase):

    def test_remove_book_1(self):
        bm = BookManagement()
        bm.add_book("book1", 5)
        bm.remove_book("book1", 2)
        self.assertEqual(bm.view_book_quantity("book1"), 3)

    def test_remove_book_2(self):
        bm = BookManagement()
        bm.add_book("book1", 2)
        bm.remove_book("book1", 2)
        self.assertEqual(bm.view_book_quantity("book1"), 0)

    def test_remove_book_3(self):
        bm = BookManagement()
        bm.add_book("book1", 2)
        bm.add_book("book2", 3)
        bm.remove_book("book1", 1)
        self.assertEqual(bm.view_book_quantity("book1"), 1)
        self.assertEqual(bm.view_book_quantity("book2"), 3)

    def test_remove_book_4(self):
        bm = BookManagement()
        bm.add_book("book1", 1)
        with self.assertRaises(Exception):
            bm.remove_book("book3", 1)

    def test_remove_book_5(self):
        bm = BookManagement()
        bm.add_book("book1", 2)
        with self.assertRaises(Exception):
            bm.remove_book("book1", 3)

import unittest

class AgentTest_view_inventory(unittest.TestCase):

    def test_view_inventory_1(self):
        bm = BookManagement()
        self.assertEqual(bm.view_inventory(), {})

    def test_view_inventory_2(self):
        bm = BookManagement()
        bm.add_book("book1", 1)
        bm.add_book("book2", 1)
        self.assertEqual(bm.view_inventory(), {"book1": 1, "book2": 1})

    def test_view_inventory_3(self):
        bm = BookManagement()
        bm.add_book("book1", 5)
        self.assertEqual(bm.view_inventory(), {"book1": 5})

    def test_view_inventory_4(self):
        bm = BookManagement()
        bm.add_book("book1", 5)
        bm.remove_book("book1", 2)
        self.assertEqual(bm.view_inventory(), {"book1": 3})

    def test_view_inventory_5(self):
        bm = BookManagement()
        bm.add_book("book3", 1)
        bm.add_book("book1", 1)
        bm.add_book("book2", 1)
        inventory = bm.view_inventory()
        self.assertIsInstance(inventory, dict)
        self.assertEqual(list(inventory.keys()), ["book1", "book2", "book3"])

import unittest

class AgentTest_view_book_quantity(unittest.TestCase):

    def test_view_book_quantity_1(self):
        bm = BookManagement()
        bm.add_book("book1")
        self.assertEqual(bm.view_book_quantity("book1"), 1)

    def test_view_book_quantity_2(self):
        bm = BookManagement()
        bm.add_book("book1", 5)
        self.assertEqual(bm.view_book_quantity("book1"), 5)

    def test_view_book_quantity_3(self):
        bm = BookManagement()
        bm.add_book("book1", 1)
        self.assertEqual(bm.view_book_quantity("book3"), 0)

    def test_view_book_quantity_4(self):
        bm = BookManagement()
        self.assertEqual(bm.view_book_quantity("book1"), 0)

    def test_view_book_quantity_5(self):
        bm = BookManagement()
        bm.add_book("book1", 2)
        bm.add_book("book2", 3)
        self.assertEqual(bm.view_book_quantity("book1"), 2)
        self.assertEqual(bm.view_book_quantity("book2"), 3)
        bm.remove_book("book1", 1)
        self.assertEqual(bm.view_book_quantity("book1"), 1)
        self.assertEqual(bm.view_book_quantity("book2"), 3)