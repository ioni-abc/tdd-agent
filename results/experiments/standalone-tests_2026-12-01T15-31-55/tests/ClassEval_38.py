import unittest


import os

import tempfile

import unittest

import openpyxl

class AgentTest_read_excel(unittest.TestCase):

    def setUp(self):
        self.processor = ExcelProcessor()
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        self.example_data = [
            ('Name', 'Age', 'Country'),
            ('John', 25, 'USA'),
            ('Alice', 30, 'Canada'),
            ('Bob', 35, 'Australia'),
            ('Julia', 28, 'Germany'),
        ]

    def _path(self, name):
        return os.path.join(self.temp_dir.name, name)

    def _write_raw_workbook(self, rows, file_name):
        workbook = openpyxl.Workbook()
        sheet = workbook.active
        for row in rows:
            sheet.append(list(row))
        workbook.save(file_name)

    def test_read_excel_1(self):
        file_name = self._path('test_read_type.xlsx')
        self._write_raw_workbook(self.example_data, file_name)

        result = self.processor.read_excel(file_name)

        self.assertIsInstance(result, list)

    def test_read_excel_2(self):
        file_name = self._path('test_data.xlsx')
        self.processor.write_excel(self.example_data, file_name)

        result = self.processor.read_excel(file_name)

        self.assertEqual([tuple(row) for row in result], self.example_data)

    def test_read_excel_3(self):
        file_name = self._path('test_row_count.xlsx')
        self.processor.write_excel(self.example_data, file_name)

        result = self.processor.read_excel(file_name)

        self.assertEqual(len(result), 5)

    def test_read_excel_4(self):
        file_name = self._path('test_numeric_type.xlsx')
        self.processor.write_excel(self.example_data, file_name)

        result = self.processor.read_excel(file_name)

        self.assertEqual(tuple(result[1])[1], 25)
        self.assertIsInstance(tuple(result[1])[1], int)

    def test_read_excel_5(self):
        file_name = self._path('external_file.xlsx')
        raw_rows = [
            ('Product', 'Price'),
            ('Apple', 3),
            ('Banana', 5),
        ]
        self._write_raw_workbook(raw_rows, file_name)

        result = self.processor.read_excel(file_name)

        self.assertEqual([tuple(row) for row in result], raw_rows)

import os

import tempfile

import unittest

import openpyxl

class AgentTest_write_excel(unittest.TestCase):

    def setUp(self):
        self.processor = ExcelProcessor()
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        self.example_data = [
            ('Name', 'Age', 'Country'),
            ('John', 25, 'USA'),
            ('Alice', 30, 'Canada'),
            ('Bob', 35, 'Australia'),
            ('Julia', 28, 'Germany'),
        ]

    def _path(self, name):
        return os.path.join(self.temp_dir.name, name)

    def _read_raw_rows(self, file_name):
        workbook = openpyxl.load_workbook(file_name)
        sheet = workbook.active
        rows = [tuple(row) for row in sheet.iter_rows(values_only=True)]
        workbook.close()
        return rows

    def test_write_excel_1(self):
        file_name = self._path('test_data.xlsx')

        result = self.processor.write_excel(self.example_data, file_name)

        self.assertEqual(result, 1)

    def test_write_excel_2(self):
        file_name = self._path('test_file_created.xlsx')

        self.processor.write_excel(self.example_data, file_name)

        self.assertTrue(os.path.isfile(file_name))

    def test_write_excel_3(self):
        file_name = self._path('test_contents.xlsx')

        self.processor.write_excel(self.example_data, file_name)

        self.assertEqual(self._read_raw_rows(file_name), self.example_data)

    def test_write_excel_4(self):
        file_name = self._path('test_numeric_cells.xlsx')

        self.processor.write_excel(self.example_data, file_name)

        rows = self._read_raw_rows(file_name)
        self.assertEqual(rows[1][1], 25)
        self.assertIsInstance(rows[1][1], int)

    def test_write_excel_5(self):
        file_name = os.path.join(self.temp_dir.name, 'missing_dir', 'output.xlsx')

        result = self.processor.write_excel(self.example_data, file_name)

        self.assertEqual(result, 0)

import os

import tempfile

import unittest

import openpyxl

class AgentTest_process_excel_data(unittest.TestCase):

    def setUp(self):
        self.processor = ExcelProcessor()
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        self._original_cwd = os.getcwd()
        os.chdir(self.temp_dir.name)
        self.addCleanup(os.chdir, self._original_cwd)
        self.example_data = [
            ('Name', 'Age', 'Country'),
            ('John', 25, 'USA'),
            ('Alice', 30, 'Canada'),
            ('Bob', 35, 'Australia'),
            ('Julia', 28, 'Germany'),
        ]
        self.source_name = self._path('source_data.xlsx')
        self._write_raw_workbook(self.example_data, self.source_name)

    def _path(self, name):
        return os.path.join(self.temp_dir.name, name)

    def _write_raw_workbook(self, rows, file_name):
        workbook = openpyxl.Workbook()
        sheet = workbook.active
        for row in rows:
            sheet.append(list(row))
        workbook.save(file_name)

    def _read_rows(self, file_name):
        workbook = openpyxl.load_workbook(file_name)
        sheet = workbook.active
        rows = [tuple(row) for row in sheet.iter_rows(values_only=True)]
        workbook.close()
        return rows

    def test_process_excel_data_1(self):
        result = self.processor.process_excel_data(1, self.source_name)

        self.assertIsInstance(result, tuple)
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0], 1)
        self.assertIsInstance(result[1], str)

    def test_process_excel_data_2(self):
        _, output_file = self.processor.process_excel_data(1, self.source_name)

        self.assertTrue(os.path.isfile(output_file))

    def test_process_excel_data_3(self):
        _, output_file = self.processor.process_excel_data(1, self.source_name)

        rows = self._read_rows(output_file)
        names = [row[0] for row in rows[1:]]
        self.assertEqual(names, ['JOHN', 'ALICE', 'BOB', 'JULIA'])

    def test_process_excel_data_4(self):
        _, output_file = self.processor.process_excel_data(3, self.source_name)

        rows = self._read_rows(output_file)
        countries = [row[2] for row in rows[1:]]
        self.assertEqual(countries, ['USA', 'CANADA', 'AUSTRALIA', 'GERMANY'])
        # Columns other than the specified one keep their original values
        names = [row[0] for row in rows[1:]]
        ages = [row[1] for row in rows[1:]]
        self.assertEqual(names, ['John', 'Alice', 'Bob', 'Julia'])
        self.assertEqual(ages, [25, 30, 35, 28])

    def test_process_excel_data_5(self):
        _, output_file = self.processor.process_excel_data(1, self.source_name)

        rows = self._read_rows(output_file)
        self.assertEqual(len(rows), len(self.example_data))