import unittest


import unittest

class AgentTest___iter__(unittest.TestCase):

    def test___iter___1(self):
        camelize_map = CamelCaseMap()
        camelize_map['first_name'] = 'John'
        it = camelize_map.__iter__()
        self.assertTrue(hasattr(it, '__next__'))
        self.assertIs(iter(it), it)

    def test___iter___2(self):
        camelize_map = CamelCaseMap()
        self.assertEqual(list(camelize_map.__iter__()), [])

    def test___iter___3(self):
        camelize_map = CamelCaseMap()
        camelize_map['first_name'] = 'John'
        camelize_map['last_name'] = 'Doe'
        camelize_map['age'] = 30
        keys = list(camelize_map.__iter__())
        self.assertEqual(len(keys), 3)
        self.assertEqual(sorted(keys), sorted(['firstName', 'lastName', 'age']))

    def test___iter___4(self):
        camelize_map = CamelCaseMap()
        camelize_map['first_name'] = 'John'
        camelize_map['last_name'] = 'Doe'
        camelize_map['age'] = 30
        keys = list(camelize_map.__iter__())
        self.assertNotIn('John', keys)
        self.assertNotIn('Doe', keys)
        self.assertNotIn(30, keys)

    def test___iter___5(self):
        camelize_map = CamelCaseMap()
        camelize_map['first_name'] = 'John'
        camelize_map['last_name'] = 'Doe'
        del camelize_map['first_name']
        keys = list(camelize_map.__iter__())
        self.assertEqual(keys, ['lastName'])

import unittest

class AgentTest___len__(unittest.TestCase):

    def test___len___1(self):
        camelize_map = CamelCaseMap()
        self.assertEqual(camelize_map.__len__(), 0)

    def test___len___2(self):
        camelize_map = CamelCaseMap()
        camelize_map['first_name'] = 'John'
        camelize_map['last_name'] = 'Doe'
        camelize_map['age'] = 30
        self.assertEqual(camelize_map.__len__(), 3)

    def test___len___3(self):
        camelize_map = CamelCaseMap()
        camelize_map['first_name'] = 'John'
        self.assertIsInstance(camelize_map.__len__(), int)

    def test___len___4(self):
        camelize_map = CamelCaseMap()
        camelize_map['first_name'] = 'John'
        camelize_map['last_name'] = 'Doe'
        camelize_map['age'] = 30
        del camelize_map['first_name']
        self.assertEqual(camelize_map.__len__(), 2)

    def test___len___5(self):
        camelize_map = CamelCaseMap()
        camelize_map['first_name'] = 'John'
        camelize_map['first_name'] = 'new name'
        self.assertEqual(camelize_map.__len__(), 1)

import unittest

class AgentTest__to_camel_case(unittest.TestCase):

    def test__to_camel_case_1(self):
        self.assertEqual(CamelCaseMap._to_camel_case('first_name'), 'firstName')

    def test__to_camel_case_2(self):
        self.assertEqual(CamelCaseMap._to_camel_case('home_phone_number'), 'homePhoneNumber')

    def test__to_camel_case_3(self):
        self.assertEqual(CamelCaseMap._to_camel_case('age'), 'age')

    def test__to_camel_case_4(self):
        camelize_map = CamelCaseMap()
        self.assertEqual(camelize_map._to_camel_case('last_name'), 'lastName')

    def test__to_camel_case_5(self):
        result = CamelCaseMap._to_camel_case('first_name')
        self.assertIsInstance(result, str)

import unittest

class AgentTest__convert_key(unittest.TestCase):

    def test__convert_key_1(self):
        camelize_map = CamelCaseMap()
        self.assertEqual(camelize_map._convert_key('first_name'), 'firstName')

    def test__convert_key_2(self):
        camelize_map = CamelCaseMap()
        self.assertEqual(camelize_map._convert_key('home_phone_number'), 'homePhoneNumber')

    def test__convert_key_3(self):
        camelize_map = CamelCaseMap()
        self.assertEqual(camelize_map._convert_key('age'), 'age')

    def test__convert_key_4(self):
        camelize_map = CamelCaseMap()
        result = camelize_map._convert_key('first_name')
        self.assertIsInstance(result, str)

    def test__convert_key_5(self):
        camelize_map = CamelCaseMap()
        self.assertEqual(
            camelize_map._convert_key('last_name'),
            CamelCaseMap._to_camel_case('last_name')
        )

import unittest

class AgentTest___getitem__(unittest.TestCase):

    def test___getitem___1(self):
        camelize_map = CamelCaseMap()
        camelize_map['first_name'] = 'John'
        self.assertEqual(camelize_map['first_name'], 'John')

    def test___getitem___2(self):
        camelize_map = CamelCaseMap()
        camelize_map['first_name'] = 'John'
        self.assertEqual(camelize_map.__getitem__('first_name'), 'John')

    def test___getitem___3(self):
        camelize_map = CamelCaseMap()
        camelize_map['first_name'] = 'John'
        camelize_map['last_name'] = 'Doe'
        camelize_map['age'] = 30
        self.assertEqual(camelize_map['first_name'], 'John')
        self.assertEqual(camelize_map['last_name'], 'Doe')
        self.assertEqual(camelize_map['age'], 30)

    def test___getitem___4(self):
        camelize_map = CamelCaseMap()
        camelize_map['first_name'] = 'John'
        camelize_map['first_name'] = 'new name'
        self.assertEqual(camelize_map['first_name'], 'new name')

    def test___getitem___5(self):
        camelize_map = CamelCaseMap()
        camelize_map['age'] = 30
        self.assertIsInstance(camelize_map['age'], int)
        self.assertEqual(camelize_map['age'], 30)

import unittest

class AgentTest___setitem__(unittest.TestCase):

    def test___setitem___1(self):
        camelize_map = CamelCaseMap()
        camelize_map['first_name'] = 'John'
        self.assertEqual(camelize_map['first_name'], 'John')

    def test___setitem___2(self):
        camelize_map = CamelCaseMap()
        result = camelize_map.__setitem__('first_name', 'John')
        self.assertIsNone(result)

    def test___setitem___3(self):
        camelize_map = CamelCaseMap()
        camelize_map['first_name'] = 'John'
        self.assertEqual(list(camelize_map.__iter__()), ['firstName'])

    def test___setitem___4(self):
        camelize_map = CamelCaseMap()
        camelize_map['first_name'] = 'John'
        camelize_map['first_name'] = 'new name'
        self.assertEqual(camelize_map['first_name'], 'new name')
        self.assertEqual(camelize_map.__len__(), 1)

    def test___setitem___5(self):
        camelize_map = CamelCaseMap()
        camelize_map.__setitem__('last_name', 'Doe')
        self.assertEqual(camelize_map['last_name'], 'Doe')
        self.assertEqual(camelize_map.__len__(), 1)

import unittest

class AgentTest___delitem__(unittest.TestCase):

    def test___delitem___1(self):
        camelize_map = CamelCaseMap()
        camelize_map['first_name'] = 'John'
        del camelize_map['first_name']
        self.assertNotIn('first_name', camelize_map)

    def test___delitem___2(self):
        camelize_map = CamelCaseMap()
        camelize_map['first_name'] = 'John'
        result = camelize_map.__delitem__('first_name')
        self.assertIsNone(result)

    def test___delitem___3(self):
        camelize_map = CamelCaseMap()
        camelize_map['first_name'] = 'John'
        camelize_map['last_name'] = 'Doe'
        camelize_map['age'] = 30
        del camelize_map['first_name']
        self.assertEqual(camelize_map.__len__(), 2)

    def test___delitem___4(self):
        camelize_map = CamelCaseMap()
        camelize_map['first_name'] = 'John'
        camelize_map['last_name'] = 'Doe'
        del camelize_map['first_name']
        self.assertEqual(camelize_map['last_name'], 'Doe')
        self.assertNotIn('firstName', list(camelize_map.__iter__()))

    def test___delitem___5(self):
        camelize_map = CamelCaseMap()
        camelize_map['first_name'] = 'John'
        camelize_map['last_name'] = 'Doe'
        camelize_map['age'] = 30
        camelize_map.__delitem__('last_name')
        self.assertNotIn('last_name', camelize_map)
        self.assertEqual(camelize_map['first_name'], 'John')
        self.assertEqual(camelize_map['age'], 30)