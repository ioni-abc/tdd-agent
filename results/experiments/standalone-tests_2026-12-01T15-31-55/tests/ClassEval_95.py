import unittest


import unittest

class AgentTest_add_product(unittest.TestCase):

    def setUp(self):
        self.warehouse = Warehouse()

    def test_add_product_1(self):
        self.warehouse.add_product(1, "product1", 3)
        self.assertEqual(self.warehouse.inventory,
                         {1: {'name': 'product1', 'quantity': 3}})

    def test_add_product_2(self):
        self.warehouse.add_product(1, "product1", 3)
        self.warehouse.add_product(1, "product1", 2)
        self.assertEqual(self.warehouse.inventory,
                         {1: {'name': 'product1', 'quantity': 5}})

    def test_add_product_3(self):
        self.warehouse.add_product(1, "product1", 3)
        self.warehouse.add_product(2, "product2", 7)
        self.assertEqual(self.warehouse.inventory,
                         {1: {'name': 'product1', 'quantity': 3},
                          2: {'name': 'product2', 'quantity': 7}})

    def test_add_product_4(self):
        self.warehouse.add_product(1, "product1", 1)
        self.warehouse.add_product(1, "product1", 1)
        self.warehouse.add_product(1, "product1", 1)
        self.assertEqual(self.warehouse.inventory,
                         {1: {'name': 'product1', 'quantity': 3}})

    def test_add_product_5(self):
        self.warehouse.add_product(1, "product1", 3)
        product = self.warehouse.inventory[1]
        self.assertEqual(set(product.keys()), {'name', 'quantity'})
        self.assertEqual(product['name'], "product1")
        self.assertEqual(product['quantity'], 3)

import unittest

class AgentTest_update_product_quantity(unittest.TestCase):

    def setUp(self):
        self.warehouse = Warehouse()

    def test_update_product_quantity_1(self):
        self.warehouse.add_product(1, "product1", 3)
        self.warehouse.update_product_quantity(1, -1)
        self.assertEqual(self.warehouse.inventory,
                         {1: {'name': 'product1', 'quantity': 2}})

    def test_update_product_quantity_2(self):
        self.warehouse.add_product(1, "product1", 3)
        self.warehouse.update_product_quantity(1, 4)
        self.assertEqual(self.warehouse.inventory,
                         {1: {'name': 'product1', 'quantity': 7}})

    def test_update_product_quantity_3(self):
        self.warehouse.add_product(1, "product1", 3)
        self.warehouse.add_product(2, "product2", 10)
        self.warehouse.update_product_quantity(1, 5)
        self.assertEqual(self.warehouse.inventory,
                         {1: {'name': 'product1', 'quantity': 8},
                          2: {'name': 'product2', 'quantity': 10}})

    def test_update_product_quantity_4(self):
        self.warehouse.add_product(1, "product1", 5)
        self.warehouse.update_product_quantity(1, -2)
        self.warehouse.update_product_quantity(1, -1)
        self.assertEqual(self.warehouse.get_product_quantity(1), 2)

    def test_update_product_quantity_5(self):
        self.warehouse.add_product(1, "product1", 3)
        self.warehouse.update_product_quantity(1, 2)
        product = self.warehouse.inventory[1]
        self.assertEqual(set(product.keys()), {'name', 'quantity'})
        self.assertEqual(product['name'], "product1")
        self.assertEqual(product['quantity'], 5)

import unittest

class AgentTest_get_product_quantity(unittest.TestCase):

    def setUp(self):
        self.warehouse = Warehouse()

    def test_get_product_quantity_1(self):
        self.warehouse.add_product(1, "product1", 3)
        self.assertEqual(self.warehouse.get_product_quantity(1), 3)

    def test_get_product_quantity_2(self):
        self.warehouse.add_product(1, "product1", 3)
        self.assertIs(self.warehouse.get_product_quantity(2), False)

    def test_get_product_quantity_3(self):
        self.assertIs(self.warehouse.get_product_quantity(1), False)

    def test_get_product_quantity_4(self):
        self.warehouse.add_product(1, "product1", 3)
        self.warehouse.update_product_quantity(1, -1)
        self.assertEqual(self.warehouse.get_product_quantity(1), 2)

    def test_get_product_quantity_5(self):
        self.warehouse.add_product(1, "product1", 3)
        self.warehouse.add_product(2, "product2", 10)
        self.assertEqual(self.warehouse.get_product_quantity(1), 3)
        self.assertEqual(self.warehouse.get_product_quantity(2), 10)
        self.assertIs(self.warehouse.get_product_quantity(3), False)

import unittest

class AgentTest_create_order(unittest.TestCase):

    def setUp(self):
        self.warehouse = Warehouse()

    def test_create_order_1(self):
        self.warehouse.add_product(1, "product1", 3)
        self.warehouse.create_order(1, 1, 2)
        self.assertEqual(self.warehouse.orders,
                         {1: {'product_id': 1, 'quantity': 2, 'status': 'Shipped'}})

    def test_create_order_2(self):
        self.warehouse.add_product(1, "product1", 3)
        result = self.warehouse.create_order(1, 2, 2)
        self.assertIs(result, False)
        self.assertEqual(self.warehouse.orders, {})

    def test_create_order_3(self):
        self.warehouse.add_product(1, "product1", 3)
        result = self.warehouse.create_order(1, 1, 5)
        self.assertIs(result, False)
        self.assertEqual(self.warehouse.orders, {})

    def test_create_order_4(self):
        self.warehouse.add_product(1, "product1", 3)
        self.warehouse.add_product(2, "product2", 10)
        self.warehouse.create_order(1, 1, 2)
        self.warehouse.create_order(2, 2, 4)
        self.assertEqual(self.warehouse.orders,
                         {1: {'product_id': 1, 'quantity': 2, 'status': 'Shipped'},
                          2: {'product_id': 2, 'quantity': 4, 'status': 'Shipped'}})

    def test_create_order_5(self):
        self.warehouse.add_product(1, "product1", 3)
        self.warehouse.create_order(1, 1, 2)
        order = self.warehouse.orders[1]
        self.assertEqual(set(order.keys()), {'product_id', 'quantity', 'status'})
        self.assertEqual(order['product_id'], 1)
        self.assertEqual(order['quantity'], 2)
        self.assertEqual(order['status'], 'Shipped')

import unittest

class AgentTest_change_order_status(unittest.TestCase):

    def setUp(self):
        self.warehouse = Warehouse()

    def test_change_order_status_1(self):
        self.warehouse.add_product(1, "product1", 3)
        self.warehouse.create_order(1, 1, 2)
        self.warehouse.change_order_status(1, "done")
        self.assertEqual(self.warehouse.orders,
                         {1: {'product_id': 1, 'quantity': 2, 'status': 'done'}})

    def test_change_order_status_2(self):
        self.warehouse.add_product(1, "product1", 3)
        self.warehouse.create_order(1, 1, 2)
        result = self.warehouse.change_order_status(2, "done")
        self.assertIs(result, False)
        self.assertEqual(self.warehouse.orders,
                         {1: {'product_id': 1, 'quantity': 2, 'status': 'Shipped'}})

    def test_change_order_status_3(self):
        self.warehouse.add_product(1, "product1", 3)
        self.warehouse.create_order(1, 1, 2)
        self.warehouse.change_order_status(1, "done")
        self.assertEqual(self.warehouse.track_order(1), 'done')

    def test_change_order_status_4(self):
        self.warehouse.add_product(1, "product1", 3)
        self.warehouse.add_product(2, "product2", 10)
        self.warehouse.create_order(1, 1, 2)
        self.warehouse.create_order(2, 2, 4)
        self.warehouse.change_order_status(1, "done")
        self.assertEqual(self.warehouse.orders,
                         {1: {'product_id': 1, 'quantity': 2, 'status': 'done'},
                          2: {'product_id': 2, 'quantity': 4, 'status': 'Shipped'}})

    def test_change_order_status_5(self):
        self.warehouse.add_product(1, "product1", 3)
        self.warehouse.create_order(1, 1, 2)
        self.warehouse.change_order_status(1, "done")
        self.warehouse.change_order_status(1, "returned")
        order = self.warehouse.orders[1]
        self.assertEqual(set(order.keys()), {'product_id', 'quantity', 'status'})
        self.assertEqual(order['product_id'], 1)
        self.assertEqual(order['quantity'], 2)
        self.assertEqual(order['status'], 'returned')

import unittest

class AgentTest_track_order(unittest.TestCase):

    def setUp(self):
        self.warehouse = Warehouse()

    def test_track_order_1(self):
        self.warehouse.add_product(1, "product1", 3)
        self.warehouse.create_order(1, 1, 2)
        self.assertEqual(self.warehouse.track_order(1), 'Shipped')

    def test_track_order_2(self):
        self.assertIs(self.warehouse.track_order(1), False)

    def test_track_order_3(self):
        self.warehouse.add_product(1, "product1", 3)
        self.warehouse.create_order(1, 1, 2)
        self.warehouse.change_order_status(1, "done")
        self.assertEqual(self.warehouse.track_order(1), 'done')

    def test_track_order_4(self):
        self.warehouse.add_product(1, "product1", 3)
        self.warehouse.add_product(2, "product2", 10)
        self.warehouse.create_order(1, 1, 2)
        self.warehouse.create_order(2, 2, 4)
        self.warehouse.change_order_status(1, "done")
        self.assertEqual(self.warehouse.track_order(1), 'done')
        self.assertEqual(self.warehouse.track_order(2), 'Shipped')

    def test_track_order_5(self):
        self.warehouse.add_product(1, "product1", 3)
        self.warehouse.create_order(1, 1, 2)
        self.assertIs(self.warehouse.track_order(2), False)
        self.assertEqual(self.warehouse.orders,
                         {1: {'product_id': 1, 'quantity': 2, 'status': 'Shipped'}})