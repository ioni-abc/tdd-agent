import unittest


import unittest

class AgentTest_select(unittest.TestCase):

    def setUp(self):
        self.sql = SQLGenerator('table1')

    def test_select_1(self):
        # Docstring example: multiple fields with a condition
        result = self.sql.select(['field1', 'field2'], 'filed3 = value1')
        self.assertEqual(result, 'SELECT field1, field2 FROM table1 WHERE filed3 = value1;')

    def test_select_2(self):
        # Single field with a comparison condition
        result = self.sql.select(['name'], 'age > 30')
        self.assertEqual(result, 'SELECT name FROM table1 WHERE age > 30;')

    def test_select_3(self):
        # Multiple fields without a condition: no WHERE clause
        result = self.sql.select(['field1', 'field2'])
        self.assertEqual(result, 'SELECT field1, field2 FROM table1;')

    def test_select_4(self):
        # Fields are kept in the order given
        result = self.sql.select(['field2', 'field1'])
        self.assertEqual(result, 'SELECT field2, field1 FROM table1;')

    def test_select_5(self):
        # No fields given: all fields are selected, as in the other SELECT examples
        result = self.sql.select(condition='field1 = value1')
        self.assertEqual(result, 'SELECT * FROM table1 WHERE field1 = value1;')

import unittest

class AgentTest_insert(unittest.TestCase):

    def setUp(self):
        self.sql = SQLGenerator('table1')

    def test_insert_1(self):
        # Docstring example: two fields, both values quoted
        result = self.sql.insert({'key1': 'value1', 'key2': 'value2'})
        self.assertEqual(result, "INSERT INTO table1 (key1, key2) VALUES ('value1', 'value2');")

    def test_insert_2(self):
        # Single field
        result = self.sql.insert({'name': 'Alice'})
        self.assertEqual(result, "INSERT INTO table1 (name) VALUES ('Alice');")

    def test_insert_3(self):
        # Fields and values are kept in the order given in the dictionary
        result = self.sql.insert({'key2': 'value2', 'key1': 'value1'})
        self.assertEqual(result, "INSERT INTO table1 (key2, key1) VALUES ('value2', 'value1');")

    def test_insert_4(self):
        # Table name comes from the constructor
        sql = SQLGenerator('users')
        result = sql.insert({'name': 'Alice', 'city': 'Paris'})
        self.assertEqual(result, "INSERT INTO users (name, city) VALUES ('Alice', 'Paris');")

    def test_insert_5(self):
        # Three fields, each value wrapped in single quotes and separated by commas
        result = self.sql.insert({'a': '1', 'b': '2', 'c': '3'})
        self.assertEqual(result, "INSERT INTO table1 (a, b, c) VALUES ('1', '2', '3');")

import unittest

class AgentTest_update(unittest.TestCase):

    def setUp(self):
        self.sql = SQLGenerator('table1')

    def test_update_1(self):
        # Docstring example: two fields updated, condition applied
        result = self.sql.update({'field1': 'new_value1', 'field2': 'new_value2'}, 'field3 = value1')
        self.assertEqual(result, "UPDATE table1 SET field1 = 'new_value1', field2 = 'new_value2' WHERE field3 = value1;")

    def test_update_2(self):
        # Single field updated with a simple condition
        result = self.sql.update({'name': 'Alice'}, 'id = 1')
        self.assertEqual(result, "UPDATE table1 SET name = 'Alice' WHERE id = 1;")

    def test_update_3(self):
        # Fields are kept in the order given in the dictionary
        result = self.sql.update({'field2': 'b', 'field1': 'a'}, 'field3 = value1')
        self.assertEqual(result, "UPDATE table1 SET field2 = 'b', field1 = 'a' WHERE field3 = value1;")

    def test_update_4(self):
        # Table name comes from the constructor
        sql = SQLGenerator('users')
        result = sql.update({'city': 'Paris'}, 'name = Alice')
        self.assertEqual(result, "UPDATE users SET city = 'Paris' WHERE name = Alice;")

    def test_update_5(self):
        # Three fields with a comparison condition, condition used as given
        result = self.sql.update({'a': '1', 'b': '2', 'c': '3'}, 'age > 30')
        self.assertEqual(result, "UPDATE table1 SET a = '1', b = '2', c = '3' WHERE age > 30;")

import unittest

class AgentTest_delete(unittest.TestCase):

    def setUp(self):
        self.sql = SQLGenerator('table1')

    def test_delete_1(self):
        # Docstring example: simple equality condition
        result = self.sql.delete("field1 = value1")
        self.assertEqual(result, 'DELETE FROM table1 WHERE field1 = value1;')

    def test_delete_2(self):
        # Comparison operator in the condition, used as given
        result = self.sql.delete('age > 30')
        self.assertEqual(result, 'DELETE FROM table1 WHERE age > 30;')

    def test_delete_3(self):
        # Table name comes from the constructor
        sql = SQLGenerator('users')
        result = sql.delete('id = 1')
        self.assertEqual(result, 'DELETE FROM users WHERE id = 1;')

    def test_delete_4(self):
        # Condition with a text value is included unchanged
        result = self.sql.delete('name = Alice')
        self.assertEqual(result, 'DELETE FROM table1 WHERE name = Alice;')

    def test_delete_5(self):
        # Compound condition expression is used as given
        result = self.sql.delete('id = 1 AND active = 0')
        self.assertEqual(result, 'DELETE FROM table1 WHERE id = 1 AND active = 0;')

import unittest

class AgentTest_select_female_under_age(unittest.TestCase):

    def setUp(self):
        self.sql = SQLGenerator('table1')

    def test_select_female_under_age_1(self):
        # Docstring example: females under 30
        result = self.sql.select_female_under_age(30)
        self.assertEqual(result, "SELECT * FROM table1 WHERE age < 30 AND gender = 'female';")

    def test_select_female_under_age_2(self):
        # The specified age is used in the condition
        result = self.sql.select_female_under_age(25)
        self.assertEqual(result, "SELECT * FROM table1 WHERE age < 25 AND gender = 'female';")

    def test_select_female_under_age_3(self):
        # Table name comes from the constructor
        sql = SQLGenerator('users')
        result = sql.select_female_under_age(30)
        self.assertEqual(result, "SELECT * FROM users WHERE age < 30 AND gender = 'female';")

    def test_select_female_under_age_4(self):
        # Result is a string terminated by a semicolon, as for the other statements
        result = self.sql.select_female_under_age(40)
        self.assertIsInstance(result, str)
        self.assertTrue(result.endswith(';'))

    def test_select_female_under_age_5(self):
        # Different age and table name together: both reflected in the statement
        sql = SQLGenerator('customers')
        result = sql.select_female_under_age(18)
        self.assertEqual(result, "SELECT * FROM customers WHERE age < 18 AND gender = 'female';")

import unittest

class AgentTest_select_by_age_range(unittest.TestCase):

    def setUp(self):
        self.sql = SQLGenerator('table1')

    def test_select_by_age_range_1(self):
        # Docstring example: range 20 to 30
        result = self.sql.select_by_age_range(20, 30)
        self.assertEqual(result, 'SELECT * FROM table1 WHERE age BETWEEN 20 AND 30;')

    def test_select_by_age_range_2(self):
        # The minimum and maximum ages are both reflected in the statement
        result = self.sql.select_by_age_range(18, 65)
        self.assertEqual(result, 'SELECT * FROM table1 WHERE age BETWEEN 18 AND 65;')

    def test_select_by_age_range_3(self):
        # Table name comes from the constructor
        sql = SQLGenerator('users')
        result = sql.select_by_age_range(20, 30)
        self.assertEqual(result, 'SELECT * FROM users WHERE age BETWEEN 20 AND 30;')

    def test_select_by_age_range_4(self):
        # Result is a string terminated by a semicolon, as for the other statements
        result = self.sql.select_by_age_range(10, 20)
        self.assertIsInstance(result, str)
        self.assertTrue(result.endswith(';'))

    def test_select_by_age_range_5(self):
        # Different range and table name together: both reflected in the statement
        sql = SQLGenerator('customers')
        result = sql.select_by_age_range(30, 40)
        self.assertEqual(result, 'SELECT * FROM customers WHERE age BETWEEN 30 AND 40;')