import unittest


import unittest

class AgentTest_insert_coin(unittest.TestCase):

    def setUp(self):
        self.machine = VendingMachine()

    def test_insert_coin_1(self):
        # Example from the docstring: inserting 1.25 returns a balance of 1.25
        result = self.machine.insert_coin(1.25)
        self.assertEqual(result, 1.25)

    def test_insert_coin_2(self):
        # Coins inserted in sequence accumulate in the balance,
        # and each call returns the balance after that insertion
        first = self.machine.insert_coin(1.0)
        second = self.machine.insert_coin(0.25)
        self.assertEqual(first, 1.0)
        self.assertEqual(second, 1.25)

    def test_insert_coin_3(self):
        # The returned value matches the machine's balance after the insertion
        result = self.machine.insert_coin(2.0)
        self.assertEqual(result, self.machine.balance)
        self.assertEqual(self.machine.balance, 2.0)

    def test_insert_coin_4(self):
        # A new vending machine starts with a balance of 0,
        # so the first insertion's return value equals the amount inserted
        self.assertEqual(self.machine.balance, 0)
        result = self.machine.insert_coin(0.5)
        self.assertEqual(result, 0.5)
        self.assertEqual(self.machine.balance, 0.5)

    def test_insert_coin_5(self):
        # The return value is a float, as specified
        result = self.machine.insert_coin(0.75)
        self.assertIsInstance(result, float)
        self.assertAlmostEqual(result, 0.75)
        result = self.machine.insert_coin(0.25)
        self.assertIsInstance(result, float)
        self.assertAlmostEqual(result, 1.0)

import unittest

class AgentTest_purchase_item(unittest.TestCase):

    def setUp(self):
        self.machine = VendingMachine()

    def test_purchase_item_1(self):
        # Example from the docstring: with a balance of 1.25, buying a Coke
        # priced at 1.25 returns a balance of 0.0
        self.machine.inventory = {'Coke': {'price': 1.25, 'quantity': 10}}
        self.machine.balance = 1.25
        result = self.machine.purchase_item('Coke')
        self.assertEqual(result, 0.0)

    def test_purchase_item_2(self):
        # Example from the docstring: purchasing a product that is not in the
        # machine returns False
        self.machine.inventory = {'Coke': {'price': 1.25, 'quantity': 10}}
        self.machine.balance = 1.25
        result = self.machine.purchase_item('Pizza')
        self.assertIs(result, False)

    def test_purchase_item_3(self):
        # A product that is out of stock cannot be purchased, so the method
        # returns False
        self.machine.inventory = {'Coke': {'price': 1.25, 'quantity': 0}}
        self.machine.balance = 5.0
        result = self.machine.purchase_item('Coke')
        self.assertIs(result, False)

    def test_purchase_item_4(self):
        # On success, the returned value is the machine's balance after the
        # product's price has been deducted
        self.machine.inventory = {'Chips': {'price': 0.75, 'quantity': 5}}
        self.machine.balance = 2.0
        result = self.machine.purchase_item('Chips')
        self.assertAlmostEqual(result, 1.25)
        self.assertAlmostEqual(self.machine.balance, 1.25)

    def test_purchase_item_5(self):
        # The return value of a successful purchase is a float, matching the
        # machine's balance after the purchase
        self.machine.inventory = {'Coke': {'price': 1.25, 'quantity': 10}}
        self.machine.balance = 3.0
        result = self.machine.purchase_item('Coke')
        self.assertIsInstance(result, float)
        self.assertEqual(result, self.machine.balance)

import unittest

class AgentTest_restock_item(unittest.TestCase):

    def setUp(self):
        self.machine = VendingMachine()

    def test_restock_item_1(self):
        # Example from the docstring: restocking a product already in the
        # machine returns True
        self.machine.inventory = {'Coke': {'price': 1.25, 'quantity': 10}}
        result = self.machine.restock_item('Coke', 10)
        self.assertIs(result, True)

    def test_restock_item_2(self):
        # Restocking replenishes the inventory, so the product's quantity
        # increases by the quantity supplied
        self.machine.inventory = {'Coke': {'price': 1.25, 'quantity': 10}}
        self.machine.restock_item('Coke', 5)
        self.assertEqual(self.machine.inventory['Coke']['quantity'], 15)

    def test_restock_item_3(self):
        # Restocking a product that is not in the machine returns False
        self.machine.inventory = {'Coke': {'price': 1.25, 'quantity': 10}}
        result = self.machine.restock_item('Pizza', 10)
        self.assertIs(result, False)

    def test_restock_item_4(self):
        # Restocking a product that is not in the machine does not add it to
        # the inventory
        self.machine.inventory = {'Coke': {'price': 1.25, 'quantity': 10}}
        self.machine.restock_item('Pizza', 10)
        self.assertNotIn('Pizza', self.machine.inventory)

    def test_restock_item_5(self):
        # Successive restocks of the same product accumulate, and each
        # successful restock returns True
        self.machine.inventory = {'Chips': {'price': 0.75, 'quantity': 0}}
        first = self.machine.restock_item('Chips', 4)
        second = self.machine.restock_item('Chips', 3)
        self.assertIs(first, True)
        self.assertIs(second, True)
        self.assertEqual(self.machine.inventory['Chips']['quantity'], 7)

import unittest

class AgentTest_add_item(unittest.TestCase):

    def setUp(self):
        self.machine = VendingMachine()

    def test_add_item_1(self):
        # Example from the docstring: adding 'Coke' at 1.25 with quantity 10
        # stores it in the inventory with its price and quantity
        self.machine.add_item('Coke', 1.25, 10)
        self.assertEqual(self.machine.inventory,
                         {'Coke': {'price': 1.25, 'quantity': 10}})

    def test_add_item_2(self):
        # add_item returns None, as specified
        result = self.machine.add_item('Coke', 1.25, 10)
        self.assertIsNone(result)

    def test_add_item_3(self):
        # Several different products can be added, and each is stored under
        # its own name with its own price and quantity
        self.machine.add_item('Coke', 1.25, 10)
        self.machine.add_item('Chips', 0.75, 5)
        self.assertIn('Coke', self.machine.inventory)
        self.assertIn('Chips', self.machine.inventory)
        self.assertEqual(self.machine.inventory['Coke'],
                         {'price': 1.25, 'quantity': 10})
        self.assertEqual(self.machine.inventory['Chips'],
                         {'price': 0.75, 'quantity': 5})

    def test_add_item_4(self):
        # Adding a product to a new machine results in an inventory holding
        # only that product, whose entry has exactly the 'price' and
        # 'quantity' keys
        self.assertEqual(self.machine.inventory, {})
        self.machine.add_item('Water', 1.0, 3)
        self.assertEqual(len(self.machine.inventory), 1)
        self.assertEqual(set(self.machine.inventory['Water'].keys()),
                         {'price', 'quantity'})

    def test_add_item_5(self):
        # The price is stored as the float supplied and the quantity as the
        # int supplied, matching the parameter types in the specification
        self.machine.add_item('Candy', 0.5, 7)
        stored = self.machine.inventory['Candy']
        self.assertIsInstance(stored['price'], float)
        self.assertIsInstance(stored['quantity'], int)
        self.assertAlmostEqual(stored['price'], 0.5)
        self.assertEqual(stored['quantity'], 7)

import unittest

class AgentTest_display_items(unittest.TestCase):

    def setUp(self):
        self.machine = VendingMachine()

    def test_display_items_1(self):
        # An empty vending machine has nothing to display, so the method
        # returns False
        result = self.machine.display_items()
        self.assertIs(result, False)

    def test_display_items_2(self):
        # Example from the docstring: a single product is displayed as
        # 'name - $price [quantity]'
        self.machine.inventory = {'Coke': {'price': 1.25, 'quantity': 10}}
        result = self.machine.display_items()
        self.assertEqual(result, 'Coke - $1.25 [10]')

    def test_display_items_3(self):
        # Every product in the machine is included in the display output,
        # each with its own price and quantity
        self.machine.inventory = {
            'Coke': {'price': 1.25, 'quantity': 10},
            'Chips': {'price': 0.75, 'quantity': 5},
        }
        result = self.machine.display_items()
        self.assertIn('Coke - $1.25 [10]', str(result))
        self.assertIn('Chips - $0.75 [5]', str(result))

    def test_display_items_4(self):
        # The price is shown with a dollar sign and two decimal places, and
        # the quantity is shown in square brackets
        self.machine.inventory = {'Water': {'price': 2.0, 'quantity': 3}}
        result = self.machine.display_items()
        self.assertEqual(result, 'Water - $2.00 [3]')

    def test_display_items_5(self):
        # A product that is out of stock is still a product in the machine,
        # so it is displayed with a quantity of 0
        self.machine.inventory = {'Candy': {'price': 0.5, 'quantity': 0}}
        result = self.machine.display_items()
        self.assertIsNot(result, False)
        self.assertIn('Candy', str(result))
        self.assertIn('[0]', str(result))