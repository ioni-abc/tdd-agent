import unittest


import unittest

import json

import os

import tempfile

class AgentTest_read_file_as_json(unittest.TestCase):

    def test_read_file_as_json_1(self):
        # Spec example: a file stored as a JSON object is returned as a dict.
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = os.path.join(tmp_dir, 'test.json')
            with open(path, 'w') as f:
                f.write('{\n    "name": "test",\n    "age": 12\n}')
            processor = TextFileProcessor(path)
            self.assertEqual(processor.read_file_as_json(), {'name': 'test', 'age': 12})

    def test_read_file_as_json_2(self):
        # Spec example: the return type is dict for JSON object content.
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = os.path.join(tmp_dir, 'test.json')
            with open(path, 'w') as f:
                f.write('{\n    "name": "test",\n    "age": 12\n}')
            processor = TextFileProcessor(path)
            self.assertIsInstance(processor.read_file_as_json(), dict)

    def test_read_file_as_json_3(self):
        # Spec: returns int/float/etc. according to the file content when it is valid JSON.
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = os.path.join(tmp_dir, 'number.json')
            with open(path, 'w') as f:
                f.write('42')
            processor = TextFileProcessor(path)
            result = processor.read_file_as_json()
            self.assertEqual(result, 42)
            self.assertIsInstance(result, int)

    def test_read_file_as_json_4(self):
        # Spec: returns str according to the file content when it is a JSON string.
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = os.path.join(tmp_dir, 'string.json')
            with open(path, 'w') as f:
                f.write('"hello"')
            processor = TextFileProcessor(path)
            result = processor.read_file_as_json()
            self.assertEqual(result, 'hello')
            self.assertIsInstance(result, str)

    def test_read_file_as_json_5(self):
        # Spec: if the file content doesn't obey JSON format, the code will raise an error.
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = os.path.join(tmp_dir, 'invalid.json')
            with open(path, 'w') as f:
                f.write('Hello world!')
            processor = TextFileProcessor(path)
            with self.assertRaises(Exception):
                processor.read_file_as_json()

import unittest

import json

import os

import tempfile

class AgentTest_read_file(unittest.TestCase):

    def test_read_file_1(self):
        # Spec example: the raw content of a JSON-formatted file is returned as the exact text, including newlines and indentation.
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = os.path.join(tmp_dir, 'test.json')
            with open(path, 'w', encoding='utf-8') as f:
                f.write('{\n    "name": "test",\n    "age": 12\n}')
            processor = TextFileProcessor(path)
            self.assertEqual(processor.read_file(), '{\n    "name": "test",\n    "age": 12\n}')

    def test_read_file_2(self):
        # Spec: the return is the same as the read() method, which returns a str.
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = os.path.join(tmp_dir, 'test.json')
            with open(path, 'w', encoding='utf-8') as f:
                f.write('{\n    "name": "test",\n    "age": 12\n}')
            processor = TextFileProcessor(path)
            self.assertIsInstance(processor.read_file(), str)

    def test_read_file_3(self):
        # Spec: returns the content of the file as is, for plain text that is not JSON.
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = os.path.join(tmp_dir, 'hello.txt')
            with open(path, 'w', encoding='utf-8') as f:
                f.write('Hello world!')
            processor = TextFileProcessor(path)
            self.assertEqual(processor.read_file(), 'Hello world!')

    def test_read_file_4(self):
        # Spec: same return as read(), so content that looks like a number is returned as a str, not parsed as JSON.
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = os.path.join(tmp_dir, 'number.txt')
            with open(path, 'w', encoding='utf-8') as f:
                f.write('42')
            processor = TextFileProcessor(path)
            result = processor.read_file()
            self.assertEqual(result, '42')
            self.assertIsInstance(result, str)

    def test_read_file_5(self):
        # Spec: returns the same as read(), so an empty file yields an empty string.
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = os.path.join(tmp_dir, 'empty.txt')
            with open(path, 'w', encoding='utf-8') as f:
                f.write('')
            processor = TextFileProcessor(path)
            self.assertEqual(processor.read_file(), '')

import unittest

import json

import os

import tempfile

class AgentTest_write_file(unittest.TestCase):

    def test_write_file_1(self):
        # Spec example: writing 'Hello world!' makes read_file() return 'Hello world!'.
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = os.path.join(tmp_dir, 'hello.txt')
            processor = TextFileProcessor(path)
            processor.write_file('Hello world!')
            self.assertEqual(processor.read_file(), 'Hello world!')

    def test_write_file_2(self):
        # Spec: write_file overwrites the file if it has already existed.
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = os.path.join(tmp_dir, 'overwrite.txt')
            with open(path, 'w', encoding='utf-8') as f:
                f.write('old content that is longer than the new one')
            processor = TextFileProcessor(path)
            processor.write_file('new')
            self.assertEqual(processor.read_file(), 'new')
            with open(path, 'r', encoding='utf-8') as f:
                self.assertEqual(f.read(), 'new')

    def test_write_file_3(self):
        # Spec: write content into the self.file_path file, which is created if it does not exist.
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = os.path.join(tmp_dir, 'new_file.txt')
            self.assertFalse(os.path.exists(path))
            processor = TextFileProcessor(path)
            processor.write_file('created')
            self.assertTrue(os.path.exists(path))
            with open(path, 'r', encoding='utf-8') as f:
                self.assertEqual(f.read(), 'created')

    def test_write_file_4(self):
        # Spec: :param content: any content. A non-string value such as an integer is accepted and written.
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = os.path.join(tmp_dir, 'number.txt')
            processor = TextFileProcessor(path)
            processor.write_file(42)
            self.assertEqual(processor.read_file(), '42')

    def test_write_file_5(self):
        # Spec: the content is written as is, preserving newlines and indentation (as in the read_file example).
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = os.path.join(tmp_dir, 'test.json')
            content = '{\n    "name": "test",\n    "age": 12\n}'
            processor = TextFileProcessor(path)
            processor.write_file(content)
            self.assertEqual(processor.read_file(), content)
            with open(path, 'r', encoding='utf-8') as f:
                self.assertEqual(f.read(), content)

import unittest

import json

import os

import tempfile

class AgentTest_process_file(unittest.TestCase):

    def test_process_file_1(self):
        # Spec example: the JSON-formatted content is filtered to 'nametestage', and the result is written back to the same file.
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = os.path.join(tmp_dir, 'test.json')
            with open(path, 'w', encoding='utf-8') as f:
                f.write('{\n    "name": "test",\n    "age": 12\n}')
            processor = TextFileProcessor(path)
            result = processor.process_file()
            self.assertEqual(result, 'nametestage')
            with open(path, 'r', encoding='utf-8') as f:
                self.assertEqual(f.read(), 'nametestage')

    def test_process_file_2(self):
        # Spec: non-alphabetic characters (spaces, punctuation) are removed from plain text.
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = os.path.join(tmp_dir, 'hello.txt')
            with open(path, 'w', encoding='utf-8') as f:
                f.write('Hello world!')
            processor = TextFileProcessor(path)
            result = processor.process_file()
            self.assertEqual(result, 'Helloworld')
            self.assertEqual(processor.read_file(), 'Helloworld')

    def test_process_file_3(self):
        # Spec: digits are non-alphabetic characters and are filtered out, while letters are kept.
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = os.path.join(tmp_dir, 'digits.txt')
            with open(path, 'w', encoding='utf-8') as f:
                f.write('abc123def')
            processor = TextFileProcessor(path)
            result = processor.process_file()
            self.assertEqual(result, 'abcdef')
            with open(path, 'r', encoding='utf-8') as f:
                self.assertEqual(f.read(), 'abcdef')

    def test_process_file_4(self):
        # Spec: the file is overwritten with the processed data; newlines and whitespace are non-alphabetic and removed, case is preserved.
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = os.path.join(tmp_dir, 'lines.txt')
            with open(path, 'w', encoding='utf-8') as f:
                f.write('Line One\nLine Two\n')
            processor = TextFileProcessor(path)
            result = processor.process_file()
            self.assertEqual(result, 'LineOneLineTwo')
            with open(path, 'r', encoding='utf-8') as f:
                self.assertEqual(f.read(), 'LineOneLineTwo')

    def test_process_file_5(self):
        # Spec: content with only non-alphabetic characters is filtered down to an empty string, which is written to the file.
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = os.path.join(tmp_dir, 'symbols.txt')
            with open(path, 'w', encoding='utf-8') as f:
                f.write('!!! 123 ???')
            processor = TextFileProcessor(path)
            result = processor.process_file()
            self.assertEqual(result, '')
            with open(path, 'r', encoding='utf-8') as f:
                self.assertEqual(f.read(), '')