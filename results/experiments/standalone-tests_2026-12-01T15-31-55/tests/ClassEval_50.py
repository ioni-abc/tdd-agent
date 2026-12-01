import unittest


import json

import os

import tempfile

import unittest

class AgentTest_read_json(unittest.TestCase):

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.processor = JSONProcessor()

    def _path(self, name):
        return os.path.join(self._tmp.name, name)

    def _write_raw(self, name, text):
        path = self._path(name)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(text)
        return path

    def test_read_json_1(self):
        path = self._write_raw('test.json', json.dumps({'name': 'test', 'age': 14}))
        result = self.processor.read_json(path)
        self.assertIsInstance(result, dict)
        self.assertEqual(result, {'name': 'test', 'age': 14})

    def test_read_json_2(self):
        path = self._path('does_not_exist.json')
        self.assertFalse(os.path.exists(path))
        result = self.processor.read_json(path)
        self.assertEqual(result, 0)

    def test_read_json_3(self):
        path = self._write_raw('malformed.json', '{"name": "test", "age": 14')
        result = self.processor.read_json(path)
        self.assertEqual(result, -1)

    def test_read_json_4(self):
        data = {
            'string': 'value',
            'number': 3.5,
            'integer': 7,
            'flag': True,
            'nothing': None,
            'items': [1, 'two', {'three': 3}],
            'nested': {'inner': {'deep': 'yes'}},
        }
        path = self._write_raw('mixed.json', json.dumps(data))
        result = self.processor.read_json(path)
        self.assertIsInstance(result, dict)
        self.assertEqual(result, data)

    def test_read_json_5(self):
        path = self._write_raw('empty.json', '')
        result = self.processor.read_json(path)
        self.assertEqual(result, -1)

import json

import os

import tempfile

import unittest

class AgentTest_write_json(unittest.TestCase):

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.processor = JSONProcessor()

    def _path(self, name):
        return os.path.join(self._tmp.name, name)

    def test_write_json_1(self):
        path = self._path('test.json')
        result = self.processor.write_json({'key1': 'value1', 'key2': 'value2'}, path)
        self.assertEqual(result, 1)
        self.assertTrue(os.path.exists(path))
        with open(path, 'r', encoding='utf-8') as f:
            self.assertEqual(json.load(f), {'key1': 'value1', 'key2': 'value2'})

    def test_write_json_2(self):
        path = self._path('test.json')
        data = {'key1': 'value1', 'key2': 'value2'}
        self.assertEqual(self.processor.write_json(data, path), 1)
        self.assertEqual(self.processor.read_json(path), {'key1': 'value1', 'key2': 'value2'})

    def test_write_json_3(self):
        path = self._path('overwrite.json')
        with open(path, 'w', encoding='utf-8') as f:
            json.dump({'old': 'data', 'stale': 1}, f)
        result = self.processor.write_json({'new': 'content'}, path)
        self.assertEqual(result, 1)
        with open(path, 'r', encoding='utf-8') as f:
            self.assertEqual(json.load(f), {'new': 'content'})

    def test_write_json_4(self):
        path = self._path('missing_dir', 'test.json')
        self.assertFalse(os.path.exists(os.path.dirname(path)))
        result = self.processor.write_json({'key': 'value'}, path)
        self.assertEqual(result, -1)

    def test_write_json_5(self):
        path = self._path('unserializable.json')
        data = {'key': object()}
        result = self.processor.write_json(data, path)
        self.assertEqual(result, -1)

import json

import os

import tempfile

import unittest

class AgentTest_process_json(unittest.TestCase):

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.processor = JSONProcessor()

    def _path(self, name):
        return os.path.join(self._tmp.name, name)

    def _write_json(self, name, data):
        path = self._path(name)
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f)
        return path

    def _load_json(self, path):
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)

    def test_process_json_1(self):
        path = self._write_json('test.json', {'key1': 'value1', 'key2': 'value2'})
        result = self.processor.process_json(path, 'key1')
        self.assertEqual(result, 1)
        self.assertEqual(self._load_json(path), {'key2': 'value2'})

    def test_process_json_2(self):
        path = self._path('does_not_exist.json')
        self.assertFalse(os.path.exists(path))
        result = self.processor.process_json(path, 'key1')
        self.assertEqual(result, 0)
        self.assertFalse(os.path.exists(path))

    def test_process_json_3(self):
        original = {'key1': 'value1', 'key2': 'value2'}
        path = self._write_json('missing_key.json', original)
        result = self.processor.process_json(path, 'no_such_key')
        self.assertEqual(result, 0)
        self.assertEqual(self._load_json(path), original)

    def test_process_json_4(self):
        original = {
            'name': 'test',
            'age': 14,
            'flag': True,
            'nothing': None,
            'items': [1, 'two', {'three': 3}],
            'nested': {'inner': {'deep': 'yes'}},
        }
        path = self._write_json('mixed.json', original)
        result = self.processor.process_json(path, 'nested')
        self.assertEqual(result, 1)
        expected = {k: v for k, v in original.items() if k != 'nested'}
        self.assertEqual(self._load_json(path), expected)

    def test_process_json_5(self):
        path = self._write_json('roundtrip.json', {'key1': 'value1', 'key2': 'value2'})
        self.assertEqual(self.processor.process_json(path, 'key1'), 1)
        self.assertEqual(self.processor.read_json(path), {'key2': 'value2'})
        self.assertEqual(self.processor.process_json(path, 'key1'), 0)
        self.assertEqual(self.processor.read_json(path), {'key2': 'value2'})