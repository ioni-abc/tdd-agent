import unittest


import unittest

import sqlite3

class AgentTest_create_table(unittest.TestCase):

    def setUp(self):
        self.db = MovieTicketDB(":memory:")

    def tearDown(self):
        self.db.connection.close()

    def test_create_table_1(self):
        # create_table should create a "tickets" table when it does not exist.
        self.db.connection.execute("DROP TABLE IF EXISTS tickets")
        self.db.connection.commit()

        self.db.create_table()

        row = self.db.connection.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name='tickets'"
        ).fetchone()
        self.assertIsNotNone(row)
        self.assertEqual(row[0], "tickets")

    def test_create_table_2(self):
        # Calling create_table when the table already exists should not raise.
        try:
            self.db.create_table()
            self.db.create_table()
        except Exception as e:
            self.fail(f"create_table raised an exception on repeated calls: {e}")

        count = self.db.connection.execute(
            "SELECT COUNT(*) FROM sqlite_master WHERE type='table' AND name='tickets'"
        ).fetchone()[0]
        self.assertEqual(count, 1)

    def test_create_table_3(self):
        # Existing data in the "tickets" table should be preserved by create_table
        # since it only creates the table if it does not exist already.
        self.db.connection.execute(
            "INSERT INTO tickets VALUES (NULL, 'Movie A', 'Theater 1', 'A1', 'John Doe')"
        )
        self.db.connection.commit()

        self.db.create_table()

        count = self.db.connection.execute("SELECT COUNT(*) FROM tickets").fetchone()[0]
        self.assertEqual(count, 1)

    def test_create_table_4(self):
        # The "tickets" table should have exactly five fields:
        # ID, movie name, theater name, seat number, and customer name.
        self.db.connection.execute("DROP TABLE IF EXISTS tickets")
        self.db.connection.commit()

        self.db.create_table()

        columns = self.db.connection.execute("PRAGMA table_info(tickets)").fetchall()
        self.assertEqual(len(columns), 5)

    def test_create_table_5(self):
        # Field types: ID is int (one integer column), and the remaining four
        # fields are str (text columns).
        self.db.connection.execute("DROP TABLE IF EXISTS tickets")
        self.db.connection.commit()

        self.db.create_table()

        columns = self.db.connection.execute("PRAGMA table_info(tickets)").fetchall()
        types = [col[2].upper() for col in columns]

        integer_columns = [t for t in types if "INT" in t]
        text_columns = [t for t in types if "CHAR" in t or "TEXT" in t]

        self.assertEqual(len(integer_columns), 1)
        self.assertEqual(len(text_columns), 4)

import unittest

import sqlite3

class AgentTest_insert_ticket(unittest.TestCase):

    def setUp(self):
        self.db = MovieTicketDB(":memory:")
        self.db.connection.execute("DROP TABLE IF EXISTS tickets")
        self.db.connection.commit()
        self.db.create_table()

    def tearDown(self):
        self.db.connection.close()

    def test_insert_ticket_1(self):
        # insert_ticket should add exactly one new row to the "tickets" table.
        before = self.db.connection.execute("SELECT COUNT(*) FROM tickets").fetchone()[0]
        self.assertEqual(before, 0)

        self.db.insert_ticket("Movie A", "Theater 1", "A1", "John Doe")

        after = self.db.connection.execute("SELECT COUNT(*) FROM tickets").fetchone()[0]
        self.assertEqual(after, 1)

    def test_insert_ticket_2(self):
        # The inserted values should be stored in the matching fields:
        # ID, movie name, theater name, seat number, customer name (in that order).
        self.db.insert_ticket("Movie A", "Theater 1", "A1", "John Doe")

        rows = self.db.connection.execute("SELECT * FROM tickets").fetchall()
        self.assertEqual(len(rows), 1)
        row = rows[0]
        self.assertEqual(len(row), 5)
        self.assertEqual(row[1:], ("Movie A", "Theater 1", "A1", "John Doe"))

    def test_insert_ticket_3(self):
        # insert_ticket is specified to return None.
        result = self.db.insert_ticket("Movie A", "Theater 1", "A1", "John Doe")
        self.assertIsNone(result)

    def test_insert_ticket_4(self):
        # Each call inserts a new ticket; earlier tickets must be kept.
        self.db.insert_ticket("Movie A", "Theater 1", "A1", "John Doe")
        self.db.insert_ticket("Movie B", "Theater 2", "B7", "Jane Roe")
        self.db.insert_ticket("Movie A", "Theater 1", "A2", "John Doe")

        rows = self.db.connection.execute(
            "SELECT movie_name_placeholder FROM tickets"
        ) if False else self.db.connection.execute("SELECT * FROM tickets").fetchall()
        self.assertEqual(len(rows), 3)
        self.assertEqual(
            [r[1:] for r in rows],
            [
                ("Movie A", "Theater 1", "A1", "John Doe"),
                ("Movie B", "Theater 2", "B7", "Jane Roe"),
                ("Movie A", "Theater 1", "A2", "John Doe"),
            ],
        )

    def test_insert_ticket_5(self):
        # The ID field is of type int, and each inserted ticket gets its own ID.
        self.db.insert_ticket("Movie A", "Theater 1", "A1", "John Doe")
        self.db.insert_ticket("Movie A", "Theater 1", "A2", "Jane Roe")

        rows = self.db.connection.execute("SELECT * FROM tickets").fetchall()
        ids = [r[0] for r in rows]
        self.assertEqual(len(ids), 2)
        for ticket_id in ids:
            self.assertIsInstance(ticket_id, int)
        self.assertEqual(len(set(ids)), 2)

import unittest

import sqlite3

class AgentTest_search_tickets_by_customer(unittest.TestCase):

    def setUp(self):
        self.db = MovieTicketDB(":memory:")
        self.db.connection.execute("DROP TABLE IF EXISTS tickets")
        self.db.connection.commit()
        self.db.create_table()

    def tearDown(self):
        self.db.connection.close()

    def test_search_tickets_by_customer_1(self):
        # search_tickets_by_customer should return a list of tuples.
        self.db.insert_ticket("Movie A", "Theater 1", "A1", "John Doe")

        result = self.db.search_tickets_by_customer("John Doe")

        self.assertIsInstance(result, list)
        for row in result:
            self.assertIsInstance(row, tuple)

    def test_search_tickets_by_customer_2(self):
        # Spec example: one inserted ticket for "John Doe" gives a result of length 1.
        self.db.insert_ticket("Movie A", "Theater 1", "A1", "John Doe")

        result = self.db.search_tickets_by_customer("John Doe")

        self.assertEqual(len(result), 1)

    def test_search_tickets_by_customer_3(self):
        # Only tickets belonging to the searched customer should be returned.
        self.db.insert_ticket("Movie A", "Theater 1", "A1", "John Doe")
        self.db.insert_ticket("Movie B", "Theater 2", "B7", "Jane Roe")
        self.db.insert_ticket("Movie C", "Theater 3", "C3", "John Doe")

        result = self.db.search_tickets_by_customer("John Doe")

        self.assertEqual(len(result), 2)
        for row in result:
            self.assertEqual(row[4], "John Doe")

    def test_search_tickets_by_customer_4(self):
        # Each returned tuple is a row from the "tickets" table: ID, movie name,
        # theater name, seat number, customer name (in that order).
        self.db.insert_ticket("Movie A", "Theater 1", "A1", "John Doe")

        result = self.db.search_tickets_by_customer("John Doe")

        self.assertEqual(len(result), 1)
        row = result[0]
        self.assertEqual(len(row), 5)
        self.assertIsInstance(row[0], int)
        self.assertEqual(row[1:], ("Movie A", "Theater 1", "A1", "John Doe"))

    def test_search_tickets_by_customer_5(self):
        # When no ticket matches the customer name, an empty list is returned.
        self.db.insert_ticket("Movie A", "Theater 1", "A1", "John Doe")

        result = self.db.search_tickets_by_customer("Nobody Here")

        self.assertIsInstance(result, list)
        self.assertEqual(len(result), 0)

import unittest

import sqlite3

class AgentTest_delete_ticket(unittest.TestCase):

    def setUp(self):
        self.db = MovieTicketDB(":memory:")
        self.db.connection.execute("DROP TABLE IF EXISTS tickets")
        self.db.connection.commit()
        self.db.create_table()

    def tearDown(self):
        self.db.connection.close()

    def test_delete_ticket_1(self):
        # delete_ticket should remove exactly one row from the "tickets" table.
        self.db.insert_ticket("Movie A", "Theater 1", "A1", "John Doe")
        self.db.insert_ticket("Movie B", "Theater 2", "B7", "Jane Roe")

        before = self.db.connection.execute("SELECT COUNT(*) FROM tickets").fetchone()[0]
        self.assertEqual(before, 2)

        ticket_id = self.db.connection.execute(
            "SELECT id FROM tickets WHERE customer_name_placeholder = 'John Doe'"
        ).fetchone() if False else self.db.connection.execute(
            "SELECT * FROM tickets"
        ).fetchall()[0][0]

        self.db.delete_ticket(ticket_id)

        after = self.db.connection.execute("SELECT COUNT(*) FROM tickets").fetchone()[0]
        self.assertEqual(after, 1)

    def test_delete_ticket_2(self):
        # The ticket with the given ID should be the one removed; its row must no longer exist.
        self.db.insert_ticket("Movie A", "Theater 1", "A1", "John Doe")
        self.db.insert_ticket("Movie B", "Theater 2", "B7", "Jane Roe")

        rows = self.db.connection.execute("SELECT * FROM tickets").fetchall()
        target_id = rows[0][0]
        kept_id = rows[1][0]

        self.db.delete_ticket(target_id)

        remaining_ids = [r[0] for r in self.db.connection.execute("SELECT * FROM tickets").fetchall()]
        self.assertNotIn(target_id, remaining_ids)
        self.assertIn(kept_id, remaining_ids)

    def test_delete_ticket_3(self):
        # delete_ticket is specified to return None.
        self.db.insert_ticket("Movie A", "Theater 1", "A1", "John Doe")
        ticket_id = self.db.connection.execute("SELECT * FROM tickets").fetchall()[0][0]

        result = self.db.delete_ticket(ticket_id)

        self.assertIsNone(result)

    def test_delete_ticket_4(self):
        # After deleting one ticket, searching by that customer should no longer
        # return the deleted ticket, but other tickets for the same customer remain.
        self.db.insert_ticket("Movie A", "Theater 1", "A1", "John Doe")
        self.db.insert_ticket("Movie C", "Theater 3", "C3", "John Doe")

        rows = self.db.connection.execute("SELECT * FROM tickets").fetchall()
        target_id = rows[0][0]

        self.db.delete_ticket(target_id)

        result = self.db.search_tickets_by_customer("John Doe")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0][1:], ("Movie C", "Theater 3", "C3", "John Doe"))

    def test_delete_ticket_5(self):
        # Deleting a ticket should leave the remaining rows' field values unchanged.
        self.db.insert_ticket("Movie A", "Theater 1", "A1", "John Doe")
        self.db.insert_ticket("Movie B", "Theater 2", "B7", "Jane Roe")
        self.db.insert_ticket("Movie C", "Theater 3", "C3", "Sam Poe")

        rows = self.db.connection.execute("SELECT * FROM tickets").fetchall()
        target_id = rows[1][0]

        self.db.delete_ticket(target_id)

        remaining = self.db.connection.execute("SELECT * FROM tickets").fetchall()
        self.assertEqual(len(remaining), 2)
        self.assertEqual(
            [r[1:] for r in remaining],
            [
                ("Movie A", "Theater 1", "A1", "John Doe"),
                ("Movie C", "Theater 3", "C3", "Sam Poe"),
            ],
        )