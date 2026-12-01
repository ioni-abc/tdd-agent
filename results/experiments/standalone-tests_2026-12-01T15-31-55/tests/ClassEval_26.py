import unittest


import unittest

import csv

import os

import tempfile

class AgentTest_read_csv(unittest.TestCase):

    def _write_file(self, directory, file_name, rows):
        path = os.path.join(directory, file_name)
        with open(path, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerows(rows)
        return path

    def test_read_csv_1(self):
        # Spec example: read_test.csv -> (['a', 'b', 'c', 'd'], [['hElLo', 'YoU', 'ME', 'LoW']])
        with tempfile.TemporaryDirectory() as tmp:
            path = self._write_file(
                tmp, 'read_test.csv',
                [['a', 'b', 'c', 'd'], ['hElLo', 'YoU', 'ME', 'LoW']]
            )
            csvProcessor = CSVProcessor()
            result = csvProcessor.read_csv(path)
            self.assertEqual(result, (['a', 'b', 'c', 'd'], [['hElLo', 'YoU', 'ME', 'LoW']]))

    def test_read_csv_2(self):
        # Returns a tuple of (title, data) where title is a list and data is a list
        with tempfile.TemporaryDirectory() as tmp:
            path = self._write_file(
                tmp, 'types.csv',
                [['x', 'y'], ['1', '2']]
            )
            csvProcessor = CSVProcessor()
            result = csvProcessor.read_csv(path)
            self.assertIsInstance(result, tuple)
            self.assertEqual(len(result), 2)
            title, data = result
            self.assertIsInstance(title, list)
            self.assertIsInstance(data, list)

    def test_read_csv_3(self):
        # First row is title; the rest is data. Title must not appear in data.
        with tempfile.TemporaryDirectory() as tmp:
            path = self._write_file(
                tmp, 'header_only_split.csv',
                [['name', 'age', 'city'], ['Alice', '30', 'Paris'], ['Bob', '25', 'Rome']]
            )
            csvProcessor = CSVProcessor()
            title, data = csvProcessor.read_csv(path)
            self.assertEqual(title, ['name', 'age', 'city'])
            self.assertEqual(data, [['Alice', '30', 'Paris'], ['Bob', '25', 'Rome']])
            self.assertNotIn(['name', 'age', 'city'], data)

    def test_read_csv_4(self):
        # A file containing only a title row gives an empty data list
        with tempfile.TemporaryDirectory() as tmp:
            path = self._write_file(
                tmp, 'title_only.csv',
                [['col1', 'col2', 'col3']]
            )
            csvProcessor = CSVProcessor()
            title, data = csvProcessor.read_csv(path)
            self.assertEqual(title, ['col1', 'col2', 'col3'])
            self.assertEqual(data, [])

    def test_read_csv_5(self):
        # Multiple data rows are kept in file order, and values are read as-is (no case change)
        with tempfile.TemporaryDirectory() as tmp:
            rows = [
                ['a', 'b'],
                ['MiXeD', 'lower'],
                ['UPPER', 'Title'],
                ['third', 'row'],
            ]
            path = self._write_file(tmp, 'multi.csv', rows)
            csvProcessor = CSVProcessor()
            title, data = csvProcessor.read_csv(path)
            self.assertEqual(title, ['a', 'b'])
            self.assertEqual(data, [
                ['MiXeD', 'lower'],
                ['UPPER', 'Title'],
                ['third', 'row'],
            ])

import unittest

import csv

import os

import tempfile

class AgentTest_write_csv(unittest.TestCase):

    def _read_back(self, path):
        with open(path, 'r', newline='') as f:
            return [row for row in csv.reader(f)]

    def test_write_csv_1(self):
        # Spec example: writing a list of rows succeeds and returns 1
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, 'write_test.csv')
            csvProcessor = CSVProcessor()
            result = csvProcessor.write_csv([['a', 'b', 'c', 'd'], ['1', '2', '3', '4']], path)
            self.assertEqual(result, 1)
            self.assertTrue(os.path.exists(path))

    def test_write_csv_2(self):
        # Spec example: the file content matches the data passed in
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, 'write_test.csv')
            csvProcessor = CSVProcessor()
            csvProcessor.write_csv([['a', 'b', 'c', 'd'], ['1', '2', '3', '4']], path)
            self.assertEqual(
                self._read_back(path),
                [['a', 'b', 'c', 'd'], ['1', '2', '3', '4']]
            )

    def test_write_csv_3(self):
        # Rows are written in order and values are written as-is (no case change)
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, 'order.csv')
            rows = [
                ['title1', 'title2'],
                ['MiXeD', 'lower'],
                ['UPPER', 'Title'],
                ['third', 'row'],
            ]
            csvProcessor = CSVProcessor()
            result = csvProcessor.write_csv(rows, path)
            self.assertEqual(result, 1)
            self.assertEqual(self._read_back(path), rows)

    def test_write_csv_4(self):
        # Returns 0 when the file cannot be written (directory does not exist)
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, 'no_such_dir', 'out.csv')
            csvProcessor = CSVProcessor()
            result = csvProcessor.write_csv([['a', 'b'], ['1', '2']], path)
            self.assertEqual(result, 0)
            self.assertFalse(os.path.exists(path))

    def test_write_csv_5(self):
        # Values containing commas, quotes and newlines are written as valid CSV
        # so that they can be read back unchanged
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, 'special.csv')
            rows = [
                ['name', 'note'],
                ['Smith, John', 'He said "hi", ok'],
                ['Line', 'first\nsecond'],
            ]
            csvProcessor = CSVProcessor()
            result = csvProcessor.write_csv(rows, path)
            self.assertEqual(result, 1)
            self.assertEqual(self._read_back(path), rows)

import unittest

import csv

import os

import tempfile

class AgentTest_process_csv_data(unittest.TestCase):

    def _write_file(self, directory, file_name, rows):
        path = os.path.join(directory, file_name)
        with open(path, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerows(rows)
        return path

    def _read_back(self, path):
        with open(path, 'r', newline='') as f:
            return [row for row in csv.reader(f)]

    def test_process_csv_data_1(self):
        # Spec example: keeping column 0 of read_test.csv gives read_test_process.csv
        # with the original title and only the capitalised column 0 data
        with tempfile.TemporaryDirectory() as tmp:
            path = self._write_file(
                tmp, 'read_test.csv',
                [['a', 'b', 'c', 'd'], ['hElLo', 'YoU', 'ME', 'LoW']]
            )
            csvProcessor = CSVProcessor()
            result = csvProcessor.process_csv_data(0, path)
            self.assertEqual(result, 1)
            out_path = os.path.join(tmp, 'read_test_process.csv')
            self.assertTrue(os.path.exists(out_path))
            self.assertEqual(
                self._read_back(out_path),
                [['a', 'b', 'c', 'd'], ['HELLO']]
            )

    def test_process_csv_data_2(self):
        # Column N is 0-based: N=2 keeps the third column, capitalised, for every data row
        with tempfile.TemporaryDirectory() as tmp:
            path = self._write_file(
                tmp, 'multi.csv',
                [
                    ['a', 'b', 'c'],
                    ['x1', 'y1', 'z1'],
                    ['x2', 'y2', 'MiXed'],
                    ['x3', 'y3', 'low'],
                ]
            )
            csvProcessor = CSVProcessor()
            result = csvProcessor.process_csv_data(2, path)
            self.assertEqual(result, 1)
            out_path = os.path.join(tmp, 'multi_process.csv')
            self.assertEqual(
                self._read_back(out_path),
                [['a', 'b', 'c'], ['Z1'], ['MIXED'], ['LOW']]
            )

    def test_process_csv_data_3(self):
        # The new file name is the old file name with '_process' added after it
        # (before the extension), and it is created alongside the original file
        with tempfile.TemporaryDirectory() as tmp:
            path = self._write_file(
                tmp, 'sales.csv',
                [['item', 'price'], ['apple', '3']]
            )
            csvProcessor = CSVProcessor()
            result = csvProcessor.process_csv_data(0, path)
            self.assertEqual(result, 1)
            self.assertTrue(os.path.exists(os.path.join(tmp, 'sales_process.csv')))
            self.assertEqual(
                self._read_back(os.path.join(tmp, 'sales_process.csv')),
                [['item', 'price'], ['APPLE']]
            )

    def test_process_csv_data_4(self):
        # Returns 0 when the file to be processed does not exist,
        # and no new processed file is created
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, 'missing.csv')
            csvProcessor = CSVProcessor()
            result = csvProcessor.process_csv_data(0, path)
            self.assertEqual(result, 0)
            self.assertFalse(os.path.exists(os.path.join(tmp, 'missing_process.csv')))

    def test_process_csv_data_5(self):
        # Capitalisation is applied to the selected column's data (including non-letter
        # characters, which are left as they are), while the title row is kept intact
        with tempfile.TemporaryDirectory() as tmp:
            path = self._write_file(
                tmp, 'mixed.csv',
                [
                    ['first', 'second'],
                    ['3rd item!', 'keep me'],
                    ['hello world', 'ignore'],
                ]
            )
            csvProcessor = CSVProcessor()
            result = csvProcessor.process_csv_data(0, path)
            self.assertEqual(result, 1)
            out_path = os.path.join(tmp, 'mixed_process.csv')
            self.assertEqual(
                self._read_back(out_path),
                [['first', 'second'], ['3RD ITEM!'], ['HELLO WORLD']]
            )