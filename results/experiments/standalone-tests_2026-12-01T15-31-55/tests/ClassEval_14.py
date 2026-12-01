import unittest


import unittest

import os

import shutil

import sqlite3

import tempfile

class AgentTest_create_table(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.db_path = os.path.join(self.temp_dir, "test_create_table.db")
        self.book_db = None

    def tearDown(self):
        if self.book_db is not None:
            self.book_db.connection.close()
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def _table_names(self):
        conn = sqlite3.connect(self.db_path)
        try:
            rows = conn.execute(
                "SELECT name FROM sqlite_master WHERE type='table'"
            ).fetchall()
            return [row[0] for row in rows]
        finally:
            conn.close()

    def test_create_table_1(self):
        # Creating the database should leave a 'book' table in the file.
        self.book_db = BookManagementDB(self.db_path)
        self.book_db.create_table()
        self.assertIn("book", self._table_names())

    def test_create_table_2(self):
        # Calling create_table on an instance whose table already exists
        # (created during __init__) must not raise an error.
        self.book_db = BookManagementDB(self.db_path)
        try:
            self.book_db.create_table()
        except Exception as e:
            self.fail(f"create_table raised an exception: {e}")

    def test_create_table_3(self):
        # Calling create_table repeatedly must not duplicate the table
        # or discard existing rows.
        self.book_db = BookManagementDB(self.db_path)
        self.book_db.connection.execute(
            "INSERT INTO book (title, author) VALUES (?, ?)", ("book1", "author")
        )
        self.book_db.connection.commit()

        self.book_db.create_table()
        self.book_db.create_table()

        count = self.book_db.connection.execute(
            "SELECT COUNT(*) FROM book"
        ).fetchone()[0]
        self.assertEqual(count, 1)
        self.assertEqual(self._table_names().count("book"), 1)

    def test_create_table_4(self):
        # The book table should have four columns, matching the shape of the
        # tuples returned by search_books: (id, title, author, availability).
        self.book_db = BookManagementDB(self.db_path)
        self.book_db.create_table()
        columns = self.book_db.connection.execute(
            "PRAGMA table_info(book)"
        ).fetchall()
        self.assertEqual(len(columns), 4)

    def test_create_table_5(self):
        # Reopening an existing database whose book table already exists
        # should keep the table and its stored data intact.
        self.book_db = BookManagementDB(self.db_path)
        self.book_db.connection.execute(
            "INSERT INTO book (title, author) VALUES (?, ?)", ("book1", "author")
        )
        self.book_db.connection.commit()
        self.book_db.connection.close()

        self.book_db = BookManagementDB(self.db_path)
        self.book_db.create_table()

        count = self.book_db.connection.execute(
            "SELECT COUNT(*) FROM book"
        ).fetchone()[0]
        self.assertEqual(count, 1)

import unittest

import os

import shutil

import sqlite3

import tempfile

class AgentTest_add_book(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.db_path = os.path.join(self.temp_dir, "test_add_book.db")
        self.book_db = None

    def tearDown(self):
        if self.book_db is not None:
            self.book_db.connection.close()
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def _fetch_all_books(self):
        return self.book_db.connection.execute(
            "SELECT id, title, author, availability FROM book ORDER BY id"
        ).fetchall()

    def test_add_book_1(self):
        # Adding a book should store a row whose title and author match the arguments.
        self.book_db = BookManagementDB(self.db_path)
        self.book_db.add_book('book1', 'author')
        rows = self._fetch_all_books()
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0][1], 'book1')
        self.assertEqual(rows[0][2], 'author')

    def test_add_book_2(self):
        # A newly added book should have availability 1 (free to borrow).
        self.book_db = BookManagementDB(self.db_path)
        self.book_db.add_book('book1', 'author')
        rows = self._fetch_all_books()
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0][3], 1)

    def test_add_book_3(self):
        # The first book added to an empty database should get id 1,
        # matching the example in the search_books docstring.
        self.book_db = BookManagementDB(self.db_path)
        self.book_db.add_book('book1', 'author')
        rows = self._fetch_all_books()
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0][0], 1)

    def test_add_book_4(self):
        # Adding two books should create two rows with distinct ids,
        # each keeping its own title and author.
        self.book_db = BookManagementDB(self.db_path)
        self.book_db.add_book('book1', 'author1')
        self.book_db.add_book('book2', 'author2')
        rows = self._fetch_all_books()
        self.assertEqual(len(rows), 2)
        self.assertNotEqual(rows[0][0], rows[1][0])
        self.assertEqual((rows[0][1], rows[0][2]), ('book1', 'author1'))
        self.assertEqual((rows[1][1], rows[1][2]), ('book2', 'author2'))

    def test_add_book_5(self):
        # An added book should be stored in the database file, so it is
        # still present after the connection is closed and the file reopened.
        self.book_db = BookManagementDB(self.db_path)
        self.book_db.add_book('book1', 'author')
        self.book_db.connection.close()

        conn = sqlite3.connect(self.db_path)
        try:
            rows = conn.execute(
                "SELECT title, author, availability FROM book"
            ).fetchall()
        finally:
            conn.close()

        self.assertEqual(rows, [('book1', 'author', 1)])

import unittest

import os

import shutil

import sqlite3

import tempfile

class AgentTest_remove_book(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.db_path = os.path.join(self.temp_dir, "test_remove_book.db")
        self.book_db = None

    def tearDown(self):
        if self.book_db is not None:
            self.book_db.connection.close()
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def _fetch_all_books(self):
        return self.book_db.connection.execute(
            "SELECT id, title, author, availability FROM book ORDER BY id"
        ).fetchall()

    def test_remove_book_1(self):
        # Removing the only book in the database should leave the book table empty.
        self.book_db = BookManagementDB(self.db_path)
        self.book_db.add_book('book1', 'author')
        self.book_db.remove_book(1)
        rows = self._fetch_all_books()
        self.assertEqual(rows, [])

    def test_remove_book_2(self):
        # Removing the book with ID 1 from two books should leave only the book with ID 2.
        self.book_db = BookManagementDB(self.db_path)
        self.book_db.add_book('book1', 'author1')
        self.book_db.add_book('book2', 'author2')
        self.book_db.remove_book(1)
        rows = self._fetch_all_books()
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0][0], 2)
        self.assertEqual((rows[0][1], rows[0][2]), ('book2', 'author2'))

    def test_remove_book_3(self):
        # Removing the book with ID 2 should leave the book with ID 1 with its title,
        # author and availability unchanged.
        self.book_db = BookManagementDB(self.db_path)
        self.book_db.add_book('book1', 'author1')
        self.book_db.add_book('book2', 'author2')
        self.book_db.remove_book(2)
        rows = self._fetch_all_books()
        self.assertEqual(rows, [(1, 'book1', 'author1', 1)])

    def test_remove_book_4(self):
        # Removing a book should only remove the row with the given ID from among
        # three books, so the remaining IDs are exactly those not removed.
        self.book_db = BookManagementDB(self.db_path)
        self.book_db.add_book('book1', 'author1')
        self.book_db.add_book('book2', 'author2')
        self.book_db.add_book('book3', 'author3')
        self.book_db.remove_book(2)
        rows = self._fetch_all_books()
        self.assertEqual([row[0] for row in rows], [1, 3])
        self.assertEqual(len(rows), 2)

    def test_remove_book_5(self):
        # A removal should be written to the database file, so the removed book is
        # still absent after the connection is closed and the file reopened.
        self.book_db = BookManagementDB(self.db_path)
        self.book_db.add_book('book1', 'author1')
        self.book_db.add_book('book2', 'author2')
        self.book_db.remove_book(1)
        self.book_db.connection.close()

        conn = sqlite3.connect(self.db_path)
        try:
            rows = conn.execute(
                "SELECT id, title, author, availability FROM book ORDER BY id"
            ).fetchall()
        finally:
            conn.close()

        self.assertEqual(rows, [(2, 'book2', 'author2', 1)])

import unittest

import os

import shutil

import sqlite3

import tempfile

class AgentTest_borrow_book(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.db_path = os.path.join(self.temp_dir, "test_borrow_book.db")
        self.book_db = None

    def tearDown(self):
        if self.book_db is not None:
            self.book_db.connection.close()
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def _fetch_all_books(self):
        return self.book_db.connection.execute(
            "SELECT id, title, author, availability FROM book ORDER BY id"
        ).fetchall()

    def test_borrow_book_1(self):
        # Borrowing a book should mark it as borrowed, so its availability
        # is no longer 1 (free to borrow).
        self.book_db = BookManagementDB(self.db_path)
        self.book_db.add_book('book1', 'author')
        self.book_db.borrow_book(1)
        rows = self._fetch_all_books()
        self.assertEqual(len(rows), 1)
        self.assertNotEqual(rows[0][3], 1)

    def test_borrow_book_2(self):
        # Borrowing book ID 1 should not change the availability of book ID 2
        # from among two books; book 2 stays free to borrow.
        self.book_db = BookManagementDB(self.db_path)
        self.book_db.add_book('book1', 'author1')
        self.book_db.add_book('book2', 'author2')
        self.book_db.borrow_book(1)
        rows = self._fetch_all_books()
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[1][0], 2)
        self.assertEqual(rows[1][3], 1)

    def test_borrow_book_3(self):
        # Borrowing a book should only update its availability; its title and
        # author must remain unchanged.
        self.book_db = BookManagementDB(self.db_path)
        self.book_db.add_book('book1', 'author1')
        self.book_db.borrow_book(1)
        rows = self._fetch_all_books()
        self.assertEqual((rows[0][0], rows[0][1], rows[0][2]), (1, 'book1', 'author1'))
        self.assertNotEqual(rows[0][3], 1)

    def test_borrow_book_4(self):
        # Borrowing a book marks it as borrowed rather than removing it, so the
        # number of rows in the book table stays the same.
        self.book_db = BookManagementDB(self.db_path)
        self.book_db.add_book('book1', 'author1')
        self.book_db.add_book('book2', 'author2')
        self.book_db.borrow_book(2)
        rows = self._fetch_all_books()
        self.assertEqual([row[0] for row in rows], [1, 2])

    def test_borrow_book_5(self):
        # A borrow should be written to the database file, so the book is still
        # marked as not free to borrow after the connection is closed and reopened.
        self.book_db = BookManagementDB(self.db_path)
        self.book_db.add_book('book1', 'author1')
        self.book_db.borrow_book(1)
        self.book_db.connection.close()

        conn = sqlite3.connect(self.db_path)
        try:
            rows = conn.execute(
                "SELECT id, title, author, availability FROM book ORDER BY id"
            ).fetchall()
        finally:
            conn.close()

        self.assertEqual(len(rows), 1)
        self.assertEqual((rows[0][0], rows[0][1], rows[0][2]), (1, 'book1', 'author1'))
        self.assertNotEqual(rows[0][3], 1)

import unittest

import os

import shutil

import sqlite3

import tempfile

class AgentTest_return_book(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.db_path = os.path.join(self.temp_dir, "test_return_book.db")
        self.book_db = None

    def tearDown(self):
        if self.book_db is not None:
            self.book_db.connection.close()
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def _fetch_all_books(self):
        return self.book_db.connection.execute(
            "SELECT id, title, author, availability FROM book ORDER BY id"
        ).fetchall()

    def test_return_book_1(self):
        # Returning a borrowed book should mark it as returned, so its availability
        # is 1 (free to borrow) again.
        self.book_db = BookManagementDB(self.db_path)
        self.book_db.add_book('book1', 'author')
        self.book_db.borrow_book(1)
        self.book_db.return_book(1)
        rows = self._fetch_all_books()
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0][3], 1)

    def test_return_book_2(self):
        # Returning book ID 1 from among two borrowed books should not change the
        # availability of book ID 2, which stays borrowed.
        self.book_db = BookManagementDB(self.db_path)
        self.book_db.add_book('book1', 'author1')
        self.book_db.add_book('book2', 'author2')
        self.book_db.borrow_book(1)
        self.book_db.borrow_book(2)
        self.book_db.return_book(1)
        rows = self._fetch_all_books()
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0][0], 1)
        self.assertEqual(rows[0][3], 1)
        self.assertEqual(rows[1][0], 2)
        self.assertNotEqual(rows[1][3], 1)

    def test_return_book_3(self):
        # Returning a book should only update its availability; its title and
        # author must remain unchanged.
        self.book_db = BookManagementDB(self.db_path)
        self.book_db.add_book('book1', 'author1')
        self.book_db.borrow_book(1)
        self.book_db.return_book(1)
        rows = self._fetch_all_books()
        self.assertEqual(rows, [(1, 'book1', 'author1', 1)])

    def test_return_book_4(self):
        # Returning a book marks it as returned rather than removing it, so the
        # number of rows and their IDs stay the same.
        self.book_db = BookManagementDB(self.db_path)
        self.book_db.add_book('book1', 'author1')
        self.book_db.add_book('book2', 'author2')
        self.book_db.add_book('book3', 'author3')
        self.book_db.borrow_book(2)
        self.book_db.return_book(2)
        rows = self._fetch_all_books()
        self.assertEqual([row[0] for row in rows], [1, 2, 3])

    def test_return_book_5(self):
        # A return should be written to the database file, so the book is still
        # marked as free to borrow after the connection is closed and reopened.
        self.book_db = BookManagementDB(self.db_path)
        self.book_db.add_book('book1', 'author1')
        self.book_db.borrow_book(1)
        self.book_db.return_book(1)
        self.book_db.connection.close()

        conn = sqlite3.connect(self.db_path)
        try:
            rows = conn.execute(
                "SELECT id, title, author, availability FROM book ORDER BY id"
            ).fetchall()
        finally:
            conn.close()

        self.assertEqual(rows, [(1, 'book1', 'author1', 1)])

import unittest

import os

import shutil

import sqlite3

import tempfile

class AgentTest_search_books(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.db_path = os.path.join(self.temp_dir, "test_search_books.db")
        self.book_db = None

    def tearDown(self):
        if self.book_db is not None:
            self.book_db.connection.close()
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_search_books_1(self):
        # Searching an empty database should return an empty list, since there
        # are no books to report.
        self.book_db = BookManagementDB(self.db_path)
        result = self.book_db.search_books()
        self.assertEqual(result, [])

    def test_search_books_2(self):
        # After adding one book, search_books should return a list containing a
        # single tuple of (id, title, author, availability), matching the
        # search_books docstring example.
        self.book_db = BookManagementDB(self.db_path)
        self.book_db.add_book('book1', 'author')
        result = self.book_db.search_books()
        self.assertIsInstance(result, list)
        self.assertEqual(result, [(1, 'book1', 'author', 1)])

    def test_search_books_3(self):
        # With several books added, search_books should return every book, one
        # tuple per book, with each tuple holding that book's own title and author.
        self.book_db = BookManagementDB(self.db_path)
        self.book_db.add_book('book1', 'author1')
        self.book_db.add_book('book2', 'author2')
        self.book_db.add_book('book3', 'author3')
        result = self.book_db.search_books()
        self.assertEqual(len(result), 3)
        for row in result:
            self.assertIsInstance(row, tuple)
            self.assertEqual(len(row), 4)
        self.assertEqual(
            sorted((row[1], row[2]) for row in result),
            [('book1', 'author1'), ('book2', 'author2'), ('book3', 'author3')]
        )

    def test_search_books_4(self):
        # Searching should reflect the current availability: after borrowing
        # book ID 1, its tuple should no longer show availability 1, while
        # book ID 2 should still show availability 1.
        self.book_db = BookManagementDB(self.db_path)
        self.book_db.add_book('book1', 'author1')
        self.book_db.add_book('book2', 'author2')
        self.book_db.borrow_book(1)
        result = {row[0]: row for row in self.book_db.search_books()}
        self.assertEqual(len(result), 2)
        self.assertEqual((result[1][1], result[1][2]), ('book1', 'author1'))
        self.assertNotEqual(result[1][3], 1)
        self.assertEqual(result[2], (2, 'book2', 'author2', 1))

    def test_search_books_5(self):
        # A removed book should no longer appear in the results of search_books;
        # only the remaining book should be returned.
        self.book_db = BookManagementDB(self.db_path)
        self.book_db.add_book('book1', 'author1')
        self.book_db.add_book('book2', 'author2')
        self.book_db.remove_book(1)
        result = self.book_db.search_books()
        self.assertEqual(result, [(2, 'book2', 'author2', 1)])