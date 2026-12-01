import unittest


import unittest

import os

import shutil

import sqlite3

import tempfile

class AgentTest_create_student_table(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.db_path = os.path.join(self.temp_dir, "students.db")
        self.processor = StudentDatabaseProcessor(self.db_path)

    def tearDown(self):
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def _table_names(self):
        conn = sqlite3.connect(self.db_path)
        try:
            cursor = conn.execute(
                "SELECT name FROM sqlite_master WHERE type='table'"
            )
            return [row[0] for row in cursor.fetchall()]
        finally:
            conn.close()

    def _table_info(self):
        conn = sqlite3.connect(self.db_path)
        try:
            cursor = conn.execute("PRAGMA table_info(students)")
            return cursor.fetchall()
        finally:
            conn.close()

    def test_create_student_table_1(self):
        # After calling create_student_table, a "students" table must exist.
        self.processor.create_student_table()
        self.assertIn("students", self._table_names())

    def test_create_student_table_2(self):
        # The "students" table must contain exactly the fields ID, name, age, gender, grade.
        self.processor.create_student_table()
        column_names = {column[1].lower() for column in self._table_info()}
        self.assertEqual(column_names, {"id", "name", "age", "gender", "grade"})

    def test_create_student_table_3(self):
        # ID, age and grade are of type int; name and gender are of type str (text).
        self.processor.create_student_table()
        declared_types = {
            column[1].lower(): column[2].upper() for column in self._table_info()
        }
        self.assertIn("INT", declared_types["id"])
        self.assertIn("INT", declared_types["age"])
        self.assertIn("INT", declared_types["grade"])
        self.assertTrue(
            "CHAR" in declared_types["name"] or "TEXT" in declared_types["name"]
        )
        self.assertTrue(
            "CHAR" in declared_types["gender"] or "TEXT" in declared_types["gender"]
        )

    def test_create_student_table_4(self):
        # Creating the table when it already exists must not raise and must not
        # remove existing data ("if it does not exist already").
        self.processor.create_student_table()
        conn = sqlite3.connect(self.db_path)
        try:
            conn.execute(
                "INSERT INTO students (name, age, gender, grade) VALUES (?, ?, ?, ?)",
                ("John", 15, "Male", 9),
            )
            conn.commit()
        finally:
            conn.close()

        try:
            self.processor.create_student_table()
        except Exception as exc:
            self.fail(f"Calling create_student_table twice raised {exc!r}")

        conn = sqlite3.connect(self.db_path)
        try:
            count = conn.execute("SELECT COUNT(*) FROM students").fetchone()[0]
        finally:
            conn.close()
        self.assertEqual(count, 1)

    def test_create_student_table_5(self):
        # The method returns None.
        result = self.processor.create_student_table()
        self.assertIsNone(result)

import unittest

import os

import shutil

import sqlite3

import tempfile

class AgentTest_insert_student(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.db_path = os.path.join(self.temp_dir, "students.db")
        self.processor = StudentDatabaseProcessor(self.db_path)
        self.processor.create_student_table()

    def tearDown(self):
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def _fetch_rows(self):
        conn = sqlite3.connect(self.db_path)
        try:
            cursor = conn.execute(
                "SELECT name, age, gender, grade FROM students ORDER BY rowid"
            )
            return cursor.fetchall()
        finally:
            conn.close()

    def _fetch_type_names(self):
        conn = sqlite3.connect(self.db_path)
        try:
            cursor = conn.execute(
                "SELECT typeof(name), typeof(age), typeof(gender), typeof(grade) "
                "FROM students ORDER BY rowid"
            )
            return cursor.fetchall()
        finally:
            conn.close()

    def test_insert_student_1(self):
        # After inserting a student, the "students" table must contain a row
        # holding that student's name, age, gender and grade.
        student_data = {'name': 'John', 'age': 15, 'gender': 'Male', 'grade': 9}
        self.processor.insert_student(student_data)
        self.assertEqual(self._fetch_rows(), [('John', 15, 'Male', 9)])

    def test_insert_student_2(self):
        # Inserting several different students must store each of them as its own row.
        self.processor.insert_student({'name': 'John', 'age': 15, 'gender': 'Male', 'grade': 9})
        self.processor.insert_student({'name': 'Mary', 'age': 16, 'gender': 'Female', 'grade': 10})
        self.processor.insert_student({'name': 'Alex', 'age': 14, 'gender': 'Male', 'grade': 8})
        self.assertEqual(
            self._fetch_rows(),
            [
                ('John', 15, 'Male', 9),
                ('Mary', 16, 'Female', 10),
                ('Alex', 14, 'Male', 8),
            ],
        )

    def test_insert_student_3(self):
        # The method returns None.
        student_data = {'name': 'John', 'age': 15, 'gender': 'Male', 'grade': 9}
        result = self.processor.insert_student(student_data)
        self.assertIsNone(result)

    def test_insert_student_4(self):
        # Inserting a new student must not alter students already in the table.
        self.processor.insert_student({'name': 'John', 'age': 15, 'gender': 'Male', 'grade': 9})
        self.processor.insert_student({'name': 'Mary', 'age': 16, 'gender': 'Female', 'grade': 10})
        rows = self._fetch_rows()
        self.assertIn(('John', 15, 'Male', 9), rows)
        self.assertIn(('Mary', 16, 'Female', 10), rows)
        self.assertEqual(len(rows), 2)

    def test_insert_student_5(self):
        # Age and grade are stored as int; name and gender are stored as text.
        self.processor.insert_student({'name': 'John', 'age': 15, 'gender': 'Male', 'grade': 9})
        self.assertEqual(
            self._fetch_type_names(),
            [('text', 'integer', 'text', 'integer')],
        )

import os

import shutil

import sqlite3

import tempfile

import unittest

class AgentTest_search_student_by_name(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.db_path = os.path.join(self.temp_dir, "students.db")
        self.processor = StudentDatabaseProcessor(self.db_path)
        self.processor.create_student_table()

    def tearDown(self):
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_search_student_by_name_1(self):
        # Searching for an inserted student returns a list holding one row
        # that contains that student's name, age, gender and grade.
        self.processor.insert_student({'name': 'John', 'age': 15, 'gender': 'Male', 'grade': 9})
        result = self.processor.search_student_by_name("John")
        self.assertEqual(len(result), 1)
        row = result[0]
        self.assertIn('John', row)
        self.assertIn(15, row)
        self.assertIn('Male', row)
        self.assertIn(9, row)

    def test_search_student_by_name_2(self):
        # The result is a list of tuples, one tuple per matching row.
        self.processor.insert_student({'name': 'John', 'age': 15, 'gender': 'Male', 'grade': 9})
        result = self.processor.search_student_by_name("John")
        self.assertIsInstance(result, list)
        self.assertTrue(len(result) > 0)
        for row in result:
            self.assertIsInstance(row, tuple)

    def test_search_student_by_name_3(self):
        # Searching for a name that is not in the table returns an empty list.
        self.processor.insert_student({'name': 'John', 'age': 15, 'gender': 'Male', 'grade': 9})
        result = self.processor.search_student_by_name("Nobody")
        self.assertEqual(result, [])

    def test_search_student_by_name_4(self):
        # All rows matching the name are returned when several students share it.
        self.processor.insert_student({'name': 'John', 'age': 15, 'gender': 'Male', 'grade': 9})
        self.processor.insert_student({'name': 'John', 'age': 17, 'gender': 'Male', 'grade': 11})
        result = self.processor.search_student_by_name("John")
        self.assertEqual(len(result), 2)
        ages = sorted(value for row in result for value in row if isinstance(value, int) and value in (15, 17))
        self.assertIn(15, ages)
        self.assertIn(17, ages)

    def test_search_student_by_name_5(self):
        # Only rows whose name matches the search are returned; other students
        # in the table are not included.
        self.processor.insert_student({'name': 'John', 'age': 15, 'gender': 'Male', 'grade': 9})
        self.processor.insert_student({'name': 'Mary', 'age': 16, 'gender': 'Female', 'grade': 10})
        result = self.processor.search_student_by_name("Mary")
        self.assertEqual(len(result), 1)
        self.assertIn('Mary', result[0])
        for row in result:
            self.assertNotIn('John', row)

import os

import shutil

import sqlite3

import tempfile

import unittest

class AgentTest_delete_student_by_name(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.db_path = os.path.join(self.temp_dir, "students.db")
        self.processor = StudentDatabaseProcessor(self.db_path)
        self.processor.create_student_table()

    def tearDown(self):
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def _fetch_rows(self):
        conn = sqlite3.connect(self.db_path)
        try:
            cursor = conn.execute(
                "SELECT name, age, gender, grade FROM students ORDER BY rowid"
            )
            return cursor.fetchall()
        finally:
            conn.close()

    def _table_names(self):
        conn = sqlite3.connect(self.db_path)
        try:
            cursor = conn.execute(
                "SELECT name FROM sqlite_master WHERE type='table'"
            )
            return [row[0] for row in cursor.fetchall()]
        finally:
            conn.close()

    def test_delete_student_by_name_1(self):
        # After deleting an inserted student by name, the "students" table must
        # no longer contain a row for that student.
        self.processor.insert_student({'name': 'John', 'age': 15, 'gender': 'Male', 'grade': 9})
        self.processor.delete_student_by_name("John")
        self.assertEqual(self._fetch_rows(), [])

    def test_delete_student_by_name_2(self):
        # Deleting one student must leave other students in the table untouched.
        self.processor.insert_student({'name': 'John', 'age': 15, 'gender': 'Male', 'grade': 9})
        self.processor.insert_student({'name': 'Mary', 'age': 16, 'gender': 'Female', 'grade': 10})
        self.processor.delete_student_by_name("John")
        self.assertEqual(self._fetch_rows(), [('Mary', 16, 'Female', 10)])

    def test_delete_student_by_name_3(self):
        # The method returns None.
        self.processor.insert_student({'name': 'John', 'age': 15, 'gender': 'Male', 'grade': 9})
        result = self.processor.delete_student_by_name("John")
        self.assertIsNone(result)

    def test_delete_student_by_name_4(self):
        # Deleting a student removes rows from the "students" table; the table
        # itself must still exist and remain usable for later inserts.
        self.processor.insert_student({'name': 'John', 'age': 15, 'gender': 'Male', 'grade': 9})
        self.processor.delete_student_by_name("John")
        self.assertIn("students", self._table_names())
        self.processor.insert_student({'name': 'Mary', 'age': 16, 'gender': 'Female', 'grade': 10})
        self.assertEqual(self._fetch_rows(), [('Mary', 16, 'Female', 10)])

    def test_delete_student_by_name_5(self):
        # Only the named student is removed; the remaining students keep their
        # exact stored values and their original order.
        self.processor.insert_student({'name': 'Alex', 'age': 14, 'gender': 'Male', 'grade': 8})
        self.processor.insert_student({'name': 'John', 'age': 15, 'gender': 'Male', 'grade': 9})
        self.processor.insert_student({'name': 'Mary', 'age': 16, 'gender': 'Female', 'grade': 10})
        self.processor.delete_student_by_name("Mary")
        self.assertEqual(
            self._fetch_rows(),
            [
                ('Alex', 14, 'Male', 8),
                ('John', 15, 'Male', 9),
            ],
        )