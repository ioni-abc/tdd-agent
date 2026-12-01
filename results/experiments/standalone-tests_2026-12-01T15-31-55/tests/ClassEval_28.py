import unittest


import unittest

import os

import shutil

import sqlite3

import tempfile

from pandas import DataFrame  # noqa: F401  (imported by the specification skeleton)

class AgentTest_create_table(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.db_path = os.path.join(self.temp_dir, "test.db")
        self.db = DatabaseProcessor(self.db_path)

    def tearDown(self):
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def _table_names(self):
        conn = sqlite3.connect(self.db_path)
        try:
            rows = conn.execute(
                "SELECT name FROM sqlite_master WHERE type='table'"
            ).fetchall()
            return {r[0] for r in rows}
        finally:
            conn.close()

    def _table_info(self, table_name):
        conn = sqlite3.connect(self.db_path)
        try:
            return conn.execute(f"PRAGMA table_info({table_name})").fetchall()
        finally:
            conn.close()

    def test_create_table_1(self):
        # create_table should create a new table with the given name in the database.
        self.db.create_table('user', 'name', 'age')
        self.assertIn('user', self._table_names())

    def test_create_table_2(self):
        # The table should contain id, key1 and key2 columns with the specified types:
        # id INTEGER, key1 TEXT, key2 INTEGER.
        self.db.create_table('user', 'name', 'age')
        info = self._table_info('user')
        columns = {row[1]: row[2].upper() for row in info}
        self.assertEqual(columns.get('id'), 'INTEGER')
        self.assertEqual(columns.get('name'), 'TEXT')
        self.assertEqual(columns.get('age'), 'INTEGER')

    def test_create_table_3(self):
        # id should be the PRIMARY KEY of the table, and only id.
        self.db.create_table('user', 'name', 'age')
        info = self._table_info('user')
        pk_columns = [row[1] for row in info if row[5] > 0]
        self.assertEqual(pk_columns, ['id'])

    def test_create_table_4(self):
        # The table should use the column names given by key1 and key2, plus id,
        # and no other columns.
        self.db.create_table('product', 'title', 'quantity')
        info = self._table_info('product')
        column_names = [row[1] for row in info]
        self.assertEqual(len(column_names), 3)
        self.assertEqual(set(column_names), {'id', 'title', 'quantity'})

    def test_create_table_5(self):
        # Calling create_table for a table that already exists should not fail
        # and should not remove existing data ("if it doesn't exist").
        self.db.create_table('user', 'name', 'age')
        conn = sqlite3.connect(self.db_path)
        conn.execute("INSERT INTO user (name, age) VALUES ('John', 25)")
        conn.commit()
        conn.close()

        try:
            self.db.create_table('user', 'name', 'age')
        except Exception as e:
            self.fail(f"create_table raised an exception for an existing table: {e}")

        conn = sqlite3.connect(self.db_path)
        try:
            rows = conn.execute("SELECT name, age FROM user").fetchall()
        finally:
            conn.close()
        self.assertEqual(rows, [('John', 25)])

class AgentTest_insert_into_database(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.db_path = os.path.join(self.temp_dir, "test.db")
        self.db = DatabaseProcessor(self.db_path)
        self.db.create_table('user', 'name', 'age')

    def tearDown(self):
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def _all_rows(self, table_name):
        conn = sqlite3.connect(self.db_path)
        try:
            return conn.execute(
                f"SELECT id, name, age FROM {table_name} ORDER BY id"
            ).fetchall()
        finally:
            conn.close()

    def test_insert_into_database_1(self):
        # insert_into_database should insert a single dictionary as a row
        # in the specified table, with its values stored in the matching columns.
        self.db.insert_into_database('user', [{'name': 'John', 'age': 25}])
        rows = self._all_rows('user')
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0][1:], ('John', 25))

    def test_insert_into_database_2(self):
        # Each dictionary in the list represents a row; all of them should be inserted
        # (as in the docstring example with John and Alice).
        self.db.insert_into_database('user', [
            {'name': 'John', 'age': 25},
            {'name': 'Alice', 'age': 30}
        ])
        rows = self._all_rows('user')
        self.assertEqual(len(rows), 2)
        self.assertEqual([r[1:] for r in rows], [('John', 25), ('Alice', 30)])

    def test_insert_into_database_3(self):
        # id is the INTEGER PRIMARY KEY and should be assigned automatically;
        # the first inserted row gets id 1 (as in the search_database example).
        self.db.insert_into_database('user', [
            {'name': 'John', 'age': 25},
            {'name': 'Alice', 'age': 30}
        ])
        rows = self._all_rows('user')
        self.assertEqual(rows[0][0], 1)
        self.assertEqual(rows[1][0], 2)

    def test_insert_into_database_4(self):
        # Inserting data should add to the existing rows of the table,
        # not replace them.
        self.db.insert_into_database('user', [{'name': 'John', 'age': 25}])
        self.db.insert_into_database('user', [{'name': 'Alice', 'age': 30}])
        rows = self._all_rows('user')
        self.assertEqual(len(rows), 2)
        self.assertEqual([r[1:] for r in rows], [('John', 25), ('Alice', 30)])

    def test_insert_into_database_5(self):
        # An empty list contains no dictionaries, so no rows should be added.
        self.db.insert_into_database('user', [])
        self.assertEqual(self._all_rows('user'), [])

import sqlite3

class AgentTest_search_database(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.db_path = os.path.join(self.temp_dir, "test.db")
        self.db = DatabaseProcessor(self.db_path)
        self.db.create_table('user', 'name', 'age')

    def tearDown(self):
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def _insert_rows(self, table_name, rows):
        conn = sqlite3.connect(self.db_path)
        try:
            for name, age in rows:
                conn.execute(
                    f"INSERT INTO {table_name} (name, age) VALUES (?, ?)",
                    (name, age),
                )
            conn.commit()
        finally:
            conn.close()

    def test_search_database_1(self):
        # search_database should return the rows whose name matches, as tuples
        # (id, name, age), as in the docstring example [(1, 'John', 25)].
        self._insert_rows('user', [('John', 25), ('Alice', 30)])
        result = self.db.search_database('user', 'John')
        self.assertEqual(result, [(1, 'John', 25)])

    def test_search_database_2(self):
        # The result is a list, and each row in it is a tuple.
        self._insert_rows('user', [('John', 25), ('Alice', 30)])
        result = self.db.search_database('user', 'Alice')
        self.assertIsInstance(result, list)
        self.assertEqual(len(result), 1)
        self.assertIsInstance(result[0], tuple)
        self.assertEqual(result[0], (2, 'Alice', 30))

    def test_search_database_3(self):
        # If no row matches the name, the method returns None.
        self._insert_rows('user', [('John', 25), ('Alice', 30)])
        result = self.db.search_database('user', 'Bob')
        self.assertIsNone(result)

    def test_search_database_4(self):
        # All rows with a matching name are returned, not just the first one.
        self._insert_rows('user', [('John', 25), ('Alice', 30), ('John', 40)])
        result = self.db.search_database('user', 'John')
        self.assertEqual(result, [(1, 'John', 25), (3, 'John', 40)])

    def test_search_database_5(self):
        # The search only looks in the specified table; rows from other
        # tables with the same name are not returned.
        self.db.create_table('customer', 'name', 'age')
        self._insert_rows('user', [('John', 25)])
        self._insert_rows('customer', [('John', 50)])
        result = self.db.search_database('user', 'John')
        self.assertEqual(result, [(1, 'John', 25)])

import os

import shutil

import sqlite3

import tempfile

class AgentTest_delete_from_database(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.db_path = os.path.join(self.temp_dir, "test.db")
        self.db = DatabaseProcessor(self.db_path)
        self.db.create_table('user', 'name', 'age')

    def tearDown(self):
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def _insert_rows(self, table_name, rows):
        conn = sqlite3.connect(self.db_path)
        try:
            for name, age in rows:
                conn.execute(
                    f"INSERT INTO {table_name} (name, age) VALUES (?, ?)",
                    (name, age),
                )
            conn.commit()
        finally:
            conn.close()

    def _all_rows(self, table_name):
        conn = sqlite3.connect(self.db_path)
        try:
            return conn.execute(
                f"SELECT id, name, age FROM {table_name} ORDER BY id"
            ).fetchall()
        finally:
            conn.close()

    def test_delete_from_database_1(self):
        # delete_from_database should remove the rows whose name matches,
        # e.g. deleting 'John' removes John's row.
        self._insert_rows('user', [('John', 25), ('Alice', 30)])
        self.db.delete_from_database('user', 'John')
        rows = self._all_rows('user')
        self.assertEqual(rows, [(2, 'Alice', 30)])

    def test_delete_from_database_2(self):
        # All rows with a matching name are deleted, not just the first one.
        self._insert_rows('user', [('John', 25), ('Alice', 30), ('John', 40)])
        self.db.delete_from_database('user', 'John')
        rows = self._all_rows('user')
        self.assertEqual(rows, [(2, 'Alice', 30)])

    def test_delete_from_database_3(self):
        # If no row matches the name, the table's rows are left unchanged.
        self._insert_rows('user', [('John', 25), ('Alice', 30)])
        self.db.delete_from_database('user', 'Bob')
        rows = self._all_rows('user')
        self.assertEqual(rows, [(1, 'John', 25), (2, 'Alice', 30)])

    def test_delete_from_database_4(self):
        # The deletion only affects the specified table; rows with the same
        # name in other tables are not deleted.
        self.db.create_table('customer', 'name', 'age')
        self._insert_rows('user', [('John', 25)])
        self._insert_rows('customer', [('John', 50)])
        self.db.delete_from_database('user', 'John')
        self.assertEqual(self._all_rows('user'), [])
        conn = sqlite3.connect(self.db_path)
        try:
            customer_rows = conn.execute(
                "SELECT id, name, age FROM customer ORDER BY id"
            ).fetchall()
        finally:
            conn.close()
        self.assertEqual(customer_rows, [(1, 'John', 50)])

    def test_delete_from_database_5(self):
        # Remaining rows keep their original values and ids after a deletion;
        # deleting one name does not alter the other rows.
        self._insert_rows('user', [('John', 25), ('Alice', 30), ('Carol', 35)])
        self.db.delete_from_database('user', 'Alice')
        rows = self._all_rows('user')
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows, [(1, 'John', 25), (3, 'Carol', 35)])