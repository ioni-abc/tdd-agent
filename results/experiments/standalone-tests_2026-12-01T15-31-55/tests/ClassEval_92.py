import unittest


import os

import shutil

import sqlite3

import tempfile

import unittest

class AgentTest_insert_user(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.temp_dir, True)
        self.db_path = os.path.join(self.temp_dir, "user_database.db")
        self.user_db = UserLoginDB(self.db_path)
        self.user_db.create_table()
        self.addCleanup(self._close_db)

    def _close_db(self):
        try:
            self.user_db.connection.close()
        except Exception:
            pass

    def test_insert_user_1(self):
        # insert_user is specified to return None
        result = self.user_db.insert_user('user1', 'pass1')
        self.assertIsNone(result)

    def test_insert_user_2(self):
        # After inserting, searching by that username finds exactly one row
        self.user_db.insert_user('user1', 'pass1')
        result = self.user_db.search_user_by_username('user1')
        self.assertEqual(len(result), 1)

    def test_insert_user_3(self):
        # The inserted user can log in with the password that was given
        self.user_db.insert_user('user1', 'pass1')
        self.assertTrue(self.user_db.validate_user_login('user1', 'pass1'))

    def test_insert_user_4(self):
        # Inserting two different users stores both, each retrievable separately
        self.user_db.insert_user('user1', 'pass1')
        self.user_db.insert_user('user2', 'pass2')
        result1 = self.user_db.search_user_by_username('user1')
        result2 = self.user_db.search_user_by_username('user2')
        self.assertEqual(len(result1), 1)
        self.assertEqual(len(result2), 1)
        self.assertTrue(any('user1' in row for row in result1))
        self.assertTrue(any('user2' in row for row in result2))

    def test_insert_user_5(self):
        # The stored password is the one supplied: a wrong password fails validation
        self.user_db.insert_user('user1', 'pass1')
        self.assertFalse(self.user_db.validate_user_login('user1', 'wrong_pass'))

import unittest

import os

import shutil

import sqlite3

import tempfile

import unittest

class AgentTest_search_user_by_username(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.temp_dir, True)
        self.db_path = os.path.join(self.temp_dir, "user_database.db")
        self.user_db = UserLoginDB(self.db_path)
        self.user_db.create_table()
        self.addCleanup(self._close_db)

    def _close_db(self):
        try:
            self.user_db.connection.close()
        except Exception:
            pass

    def test_search_user_by_username_1(self):
        # The result is a list whose elements are tuples (rows of the "users" table)
        self.user_db.insert_user('user1', 'pass1')
        result = self.user_db.search_user_by_username('user1')
        self.assertIsInstance(result, list)
        for row in result:
            self.assertIsInstance(row, tuple)

    def test_search_user_by_username_2(self):
        # Searching for an inserted username returns exactly one matching row
        self.user_db.insert_user('user1', 'pass1')
        result = self.user_db.search_user_by_username('user1')
        self.assertEqual(len(result), 1)
        self.assertTrue(any('user1' in row for row in result))

    def test_search_user_by_username_3(self):
        # Searching in an empty "users" table returns an empty list
        result = self.user_db.search_user_by_username('user1')
        self.assertIsInstance(result, list)
        self.assertEqual(len(result), 0)

    def test_search_user_by_username_4(self):
        # Searching for a username that was never inserted returns no rows,
        # even when other users exist in the table
        self.user_db.insert_user('user1', 'pass1')
        result = self.user_db.search_user_by_username('unknown_user')
        self.assertIsInstance(result, list)
        self.assertEqual(len(result), 0)

    def test_search_user_by_username_5(self):
        # With several users stored, only the rows matching the searched username are returned
        self.user_db.insert_user('user1', 'pass1')
        self.user_db.insert_user('user2', 'pass2')
        result = self.user_db.search_user_by_username('user2')
        self.assertEqual(len(result), 1)
        self.assertTrue(any('user2' in row for row in result))
        self.assertFalse(any('user1' in row for row in result))

import unittest

import os

import shutil

import sqlite3

import tempfile

import unittest

class AgentTest_delete_user_by_username(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.temp_dir, True)
        self.db_path = os.path.join(self.temp_dir, "user_database.db")
        self.user_db = UserLoginDB(self.db_path)
        self.user_db.create_table()
        self.addCleanup(self._close_db)

    def _close_db(self):
        try:
            self.user_db.connection.close()
        except Exception:
            pass

    def test_delete_user_by_username_1(self):
        # delete_user_by_username is specified to return None
        self.user_db.insert_user('user1', 'pass1')
        result = self.user_db.delete_user_by_username('user1')
        self.assertIsNone(result)

    def test_delete_user_by_username_2(self):
        # After deleting a user, searching by that username finds no rows
        self.user_db.insert_user('user1', 'pass1')
        self.user_db.delete_user_by_username('user1')
        result = self.user_db.search_user_by_username('user1')
        self.assertIsInstance(result, list)
        self.assertEqual(len(result), 0)

    def test_delete_user_by_username_3(self):
        # A deleted user is no longer in the database, so login validation fails
        self.user_db.insert_user('user1', 'pass1')
        self.user_db.delete_user_by_username('user1')
        self.assertFalse(self.user_db.validate_user_login('user1', 'pass1'))

    def test_delete_user_by_username_4(self):
        # Deleting one user leaves the other stored users intact and retrievable
        self.user_db.insert_user('user1', 'pass1')
        self.user_db.insert_user('user2', 'pass2')
        self.user_db.delete_user_by_username('user1')
        result = self.user_db.search_user_by_username('user2')
        self.assertEqual(len(result), 1)
        self.assertTrue(any('user2' in row for row in result))
        self.assertTrue(self.user_db.validate_user_login('user2', 'pass2'))

    def test_delete_user_by_username_5(self):
        # After deletion, the same username can be inserted again and log in
        # with the newly supplied password, while the old password no longer works
        self.user_db.insert_user('user1', 'pass1')
        self.user_db.delete_user_by_username('user1')
        self.user_db.insert_user('user1', 'new_pass')
        self.assertTrue(self.user_db.validate_user_login('user1', 'new_pass'))
        self.assertFalse(self.user_db.validate_user_login('user1', 'pass1'))

import unittest

import os

import shutil

import sqlite3

import tempfile

class AgentTest_validate_user_login(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.temp_dir, True)
        self.db_path = os.path.join(self.temp_dir, "user_database.db")
        self.user_db = UserLoginDB(self.db_path)
        self.user_db.create_table()
        self.addCleanup(self._close_db)

    def _close_db(self):
        try:
            self.user_db.connection.close()
        except Exception:
            pass

    def test_validate_user_login_1(self):
        # With the correct username and password of a stored user, login is allowed and the result is a bool True
        self.user_db.insert_user('user1', 'pass1')
        result = self.user_db.validate_user_login('user1', 'pass1')
        self.assertIsInstance(result, bool)
        self.assertIs(result, True)

    def test_validate_user_login_2(self):
        # A stored user with an incorrect password cannot log in; the result is a bool False
        self.user_db.insert_user('user1', 'pass1')
        result = self.user_db.validate_user_login('user1', 'wrong_pass')
        self.assertIsInstance(result, bool)
        self.assertIs(result, False)

    def test_validate_user_login_3(self):
        # A username that is not in the database cannot log in, even with some password
        self.user_db.insert_user('user1', 'pass1')
        result = self.user_db.validate_user_login('unknown_user', 'pass1')
        self.assertIsInstance(result, bool)
        self.assertIs(result, False)

    def test_validate_user_login_4(self):
        # With no users stored, any login attempt is refused
        result = self.user_db.validate_user_login('user1', 'pass1')
        self.assertIsInstance(result, bool)
        self.assertIs(result, False)

    def test_validate_user_login_5(self):
        # With several users stored, each user logs in only with their own password
        self.user_db.insert_user('user1', 'pass1')
        self.user_db.insert_user('user2', 'pass2')
        self.assertIs(self.user_db.validate_user_login('user1', 'pass1'), True)
        self.assertIs(self.user_db.validate_user_login('user2', 'pass2'), True)
        self.assertIs(self.user_db.validate_user_login('user1', 'pass2'), False)
        self.assertIs(self.user_db.validate_user_login('user2', 'pass1'), False)