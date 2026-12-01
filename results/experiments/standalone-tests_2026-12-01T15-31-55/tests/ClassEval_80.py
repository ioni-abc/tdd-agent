import unittest


import unittest

class AgentTest_select(unittest.TestCase):

    def test_select_1(self):
        # Example from the docstring: columns and a single where condition
        result = SQLQueryBuilder.select('table1', columns=["col1", "col2"], where={"age": 15})
        self.assertEqual(result, "SELECT col1, col2 FROM table1 WHERE age='15'")

    def test_select_2(self):
        # Default columns is '*' and default where is None, so no WHERE clause
        result = SQLQueryBuilder.select('table1')
        self.assertEqual(result, "SELECT * FROM table1")

    def test_select_3(self):
        # A list of columns with no where condition
        result = SQLQueryBuilder.select('table1', columns=["col1", "col2"])
        self.assertEqual(result, "SELECT col1, col2 FROM table1")

    def test_select_4(self):
        # Multiple where conditions are joined with AND, and each value is quoted
        result = SQLQueryBuilder.select('table1', where={'name': 'Test', 'age': 14})
        self.assertEqual(result, "SELECT * FROM table1 WHERE name='Test' AND age='14'")

    def test_select_5(self):
        # Explicit where=None with a column list produces no WHERE clause
        result = SQLQueryBuilder.select('table1', columns=['name'], where=None)
        self.assertEqual(result, "SELECT name FROM table1")

import unittest

class AgentTest_insert(unittest.TestCase):

    def test_insert_1(self):
        # Example from the docstring: multiple columns, string and integer values
        result = SQLQueryBuilder.insert('table1', {'name': 'Test', 'age': 14})
        self.assertEqual(result, "INSERT INTO table1 (name, age) VALUES ('Test', '14')")

    def test_insert_2(self):
        # A single key/value pair produces a single column and a single quoted value
        result = SQLQueryBuilder.insert('table1', {'name': 'Test'})
        self.assertEqual(result, "INSERT INTO table1 (name) VALUES ('Test')")

    def test_insert_3(self):
        # Column order and value order follow the order of the data dict
        result = SQLQueryBuilder.insert('table1', {'age': 14, 'name': 'Test'})
        self.assertEqual(result, "INSERT INTO table1 (age, name) VALUES ('14', 'Test')")

    def test_insert_4(self):
        # The table name is taken from the parameter; integer values are quoted as strings
        result = SQLQueryBuilder.insert('users', {'email': 'a@b.com', 'active': 1})
        self.assertEqual(result, "INSERT INTO users (email, active) VALUES ('a@b.com', '1')")

    def test_insert_5(self):
        # Every value is quoted, including zero, and each column keeps its own value
        result = SQLQueryBuilder.insert('table1', {'score': 0, 'level': 3, 'title': 'Admin'})
        self.assertEqual(result, "INSERT INTO table1 (score, level, title) VALUES ('0', '3', 'Admin')")

class AgentTest_delete(unittest.TestCase):

    def test_delete_1(self):
        # Example from the docstring: two where conditions joined with AND, values quoted
        result = SQLQueryBuilder.delete('table1', {'name': 'Test', 'age': 14})
        self.assertEqual(result, "DELETE FROM table1 WHERE name='Test' AND age='14'")

    def test_delete_2(self):
        # A single where condition produces a WHERE clause with no AND
        result = SQLQueryBuilder.delete('table1', {'age': 15})
        self.assertEqual(result, "DELETE FROM table1 WHERE age='15'")

    def test_delete_3(self):
        # The table name is taken from the parameter
        result = SQLQueryBuilder.delete('users', {'email': 'a@b.com'})
        self.assertEqual(result, "DELETE FROM users WHERE email='a@b.com'")

    def test_delete_4(self):
        # Conditions keep the order of the where dict
        result = SQLQueryBuilder.delete('table1', {'age': 14, 'name': 'Test'})
        self.assertEqual(result, "DELETE FROM table1 WHERE age='14' AND name='Test'")

    def test_delete_5(self):
        # Three conditions are all joined with AND, and zero is quoted as a string
        result = SQLQueryBuilder.delete('table1', {'score': 0, 'level': 3, 'title': 'Admin'})
        self.assertEqual(result, "DELETE FROM table1 WHERE score='0' AND level='3' AND title='Admin'")

import unittest

class AgentTest_update(unittest.TestCase):

    def test_update_1(self):
        # Example from the docstring: two SET assignments and one where condition
        result = SQLQueryBuilder.update('table1', {'name': 'Test2', 'age': 15}, where={'name': 'Test'})
        self.assertEqual(result, "UPDATE table1 SET name='Test2', age='15' WHERE name='Test'")

    def test_update_2(self):
        # Without a where argument (default None), no WHERE clause is produced
        result = SQLQueryBuilder.update('table1', {'name': 'Test2'})
        self.assertEqual(result, "UPDATE table1 SET name='Test2'")

    def test_update_3(self):
        # Multiple where conditions are joined with AND, and each value is quoted
        result = SQLQueryBuilder.update('table1', {'name': 'Test2'}, where={'name': 'Test', 'age': 14})
        self.assertEqual(result, "UPDATE table1 SET name='Test2' WHERE name='Test' AND age='14'")

    def test_update_4(self):
        # The table name is taken from the parameter; integer values are quoted as strings
        result = SQLQueryBuilder.update('users', {'active': 1}, where={'id': 7})
        self.assertEqual(result, "UPDATE users SET active='1' WHERE id='7'")

    def test_update_5(self):
        # SET assignments keep the order of the data dict; zero is quoted as a string
        result = SQLQueryBuilder.update('table1', {'score': 0, 'level': 3, 'title': 'Admin'}, where={'title': 'Guest'})
        self.assertEqual(result, "UPDATE table1 SET score='0', level='3', title='Admin' WHERE title='Guest'")