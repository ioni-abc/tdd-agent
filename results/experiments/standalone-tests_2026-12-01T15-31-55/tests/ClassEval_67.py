import unittest


import unittest

class AgentTest_add_dish(unittest.TestCase):

    def test_add_dish_1(self):
        order = Order()
        order.menu.append({"dish": "dish1", "price": 10, "count": 5})
        self.assertTrue(order.add_dish({"dish": "dish1", "price": 10, "count": 3}))

    def test_add_dish_2(self):
        order = Order()
        order.menu.append({"dish": "dish1", "price": 10, "count": 5})
        self.assertFalse(order.add_dish({"dish": "dish1", "price": 10, "count": 6}))
        self.assertEqual(order.selected_dishes, [])

    def test_add_dish_3(self):
        order = Order()
        order.menu.append({"dish": "dish1", "price": 10, "count": 5})
        order.add_dish({"dish": "dish1", "price": 10, "count": 3})
        self.assertEqual(order.menu[0]["count"], 2)

    def test_add_dish_4(self):
        order = Order()
        order.menu.append({"dish": "dish1", "price": 10, "count": 5})
        order.add_dish({"dish": "dish1", "price": 10, "count": 6})
        self.assertEqual(order.menu[0]["count"], 5)

    def test_add_dish_5(self):
        order = Order()
        order.menu.append({"dish": "dish1", "price": 10, "count": 5})
        self.assertFalse(order.add_dish({"dish": "unknown", "price": 10, "count": 1}))
        self.assertEqual(order.selected_dishes, [])

import unittest

class AgentTest_calculate_total(unittest.TestCase):

    def test_calculate_total_1(self):
        order = Order()
        order.menu.append({"dish": "dish1", "price": 10, "count": 5})
        order.sales = {"dish1": 0.8}
        order.add_dish({"dish": "dish1", "price": 10, "count": 4})
        total = order.calculate_total()
        self.assertIsInstance(total, float)
        self.assertAlmostEqual(total, 32.0)

    def test_calculate_total_2(self):
        order = Order()
        order.menu.append({"dish": "dish1", "price": 10, "count": 5})
        order.menu.append({"dish": "dish2", "price": 5, "count": 6})
        order.sales = {"dish1": 0.8, "dish2": 0.5}
        order.add_dish({"dish": "dish1", "price": 10, "count": 2})
        order.add_dish({"dish": "dish2", "price": 5, "count": 4})
        self.assertAlmostEqual(order.calculate_total(), 26.0)

    def test_calculate_total_3(self):
        order = Order()
        order.menu.append({"dish": "dish1", "price": 12.5, "count": 10})
        order.sales = {"dish1": 1}
        order.add_dish({"dish": "dish1", "price": 12.5, "count": 2})
        self.assertAlmostEqual(order.calculate_total(), 25.0)

    def test_calculate_total_4(self):
        order = Order()
        order.menu.append({"dish": "dish1", "price": 10, "count": 5})
        order.sales = {"dish1": 0.8}
        order.add_dish({"dish": "dish1", "price": 10, "count": 3})
        self.assertFalse(order.add_dish({"dish": "dish1", "price": 10, "count": 6}))
        self.assertAlmostEqual(order.calculate_total(), 24.0)

    def test_calculate_total_5(self):
        order = Order()
        order.menu.append({"dish": "dish1", "price": 10, "count": 5})
        order.sales = {"dish1": 0.8}
        order.add_dish({"dish": "dish1", "price": 10, "count": 2})
        order.add_dish({"dish": "dish1", "price": 10, "count": 3})
        self.assertAlmostEqual(order.calculate_total(), 40.0)

import unittest

class AgentTest_checkout(unittest.TestCase):

    def test_checkout_1(self):
        order = Order()
        order.menu.append({"dish": "dish1", "price": 10, "count": 5})
        order.sales = {"dish1": 0.8}
        self.assertIs(order.checkout(), False)

    def test_checkout_2(self):
        order = Order()
        order.menu.append({"dish": "dish1", "price": 10, "count": 5})
        order.sales = {"dish1": 0.8}
        order.add_dish({"dish": "dish1", "price": 10, "count": 4})
        self.assertAlmostEqual(order.checkout(), 32.0)

    def test_checkout_3(self):
        order = Order()
        order.menu.append({"dish": "dish1", "price": 10, "count": 5})
        order.sales = {"dish1": 0.8}
        order.add_dish({"dish": "dish1", "price": 10, "count": 4})
        total = order.checkout()
        self.assertIsInstance(total, float)
        self.assertAlmostEqual(total, order.calculate_total())

    def test_checkout_4(self):
        order = Order()
        order.menu.append({"dish": "dish1", "price": 10, "count": 5})
        order.menu.append({"dish": "dish2", "price": 5, "count": 6})
        order.sales = {"dish1": 0.8, "dish2": 0.5}
        order.add_dish({"dish": "dish1", "price": 10, "count": 2})
        order.add_dish({"dish": "dish2", "price": 5, "count": 4})
        self.assertAlmostEqual(order.checkout(), 26.0)

    def test_checkout_5(self):
        order = Order()
        order.menu.append({"dish": "dish1", "price": 10, "count": 5})
        order.sales = {"dish1": 0.8}
        order.add_dish({"dish": "dish1", "price": 10, "count": 4})
        self.assertFalse(order.add_dish({"dish": "dish1", "price": 10, "count": 6}))
        self.assertAlmostEqual(order.checkout(), 32.0)