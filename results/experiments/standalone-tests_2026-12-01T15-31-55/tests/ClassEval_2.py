import unittest


import unittest

class AgentTest_get_argument(unittest.TestCase):

    def test_get_argument_1(self):
        parser = ArgumentParser()
        parser.arguments = {'key1': 'value1', 'arg2': 'value2', 'option1': True}
        self.assertEqual(parser.get_argument('arg2'), 'value2')

    def test_get_argument_2(self):
        parser = ArgumentParser()
        parser.arguments = {'arg1': 'value1', 'arg2': 'value2', 'option1': True, 'option2': True}
        self.assertIs(parser.get_argument('option1'), True)

    def test_get_argument_3(self):
        parser = ArgumentParser()
        parser.arguments = {'arg1': 'value1', 'arg2': 'value2'}
        self.assertIsNone(parser.get_argument('missing_arg'))

    def test_get_argument_4(self):
        parser = ArgumentParser()
        self.assertIsNone(parser.get_argument('arg1'))

    def test_get_argument_5(self):
        parser = ArgumentParser()
        parser.arguments = {'arg1': 21, 'arg2': 'value2'}
        self.assertEqual(parser.get_argument('arg1'), 21)
        self.assertEqual(parser.get_argument('arg2'), 'value2')

import unittest

class AgentTest_add_argument(unittest.TestCase):

    def test_add_argument_1(self):
        parser = ArgumentParser()
        parser.add_argument('arg1', True, 'int')
        self.assertEqual(parser.required, {'arg1'})

    def test_add_argument_2(self):
        parser = ArgumentParser()
        parser.add_argument('arg1', True, 'int')
        self.assertEqual(parser.types, {'arg1': 'int'})

    def test_add_argument_3(self):
        parser = ArgumentParser()
        parser.add_argument('arg1')
        self.assertNotIn('arg1', parser.required)
        self.assertEqual(parser.required, set())

    def test_add_argument_4(self):
        parser = ArgumentParser()
        parser.add_argument('arg1')
        self.assertEqual(parser.types, {'arg1': str})

    def test_add_argument_5(self):
        parser = ArgumentParser()
        parser.add_argument('arg1', True, 'int')
        parser.add_argument('arg2', False, 'float')
        self.assertEqual(parser.required, {'arg1'})
        self.assertEqual(parser.types, {'arg1': 'int', 'arg2': 'float'})

import unittest

class AgentTest__convert_type(unittest.TestCase):

    def test__convert_type_1(self):
        parser = ArgumentParser()
        parser.types = {'arg1': int}
        result = parser._convert_type('arg1', '21')
        self.assertEqual(result, 21)
        self.assertIsInstance(result, int)

    def test__convert_type_2(self):
        parser = ArgumentParser()
        parser.types = {'arg2': float}
        result = parser._convert_type('arg2', '3.5')
        self.assertEqual(result, 3.5)
        self.assertIsInstance(result, float)

    def test__convert_type_3(self):
        parser = ArgumentParser()
        parser.types = {'arg1': int}
        self.assertEqual(parser._convert_type('arg1', 'abc'), 'abc')

    def test__convert_type_4(self):
        parser = ArgumentParser()
        parser.types = {'arg1': int}
        self.assertEqual(parser._convert_type('unknown_arg', '21'), '21')

    def test__convert_type_5(self):
        parser = ArgumentParser()
        parser.add_argument('arg1', arg_type=int)
        parser.add_argument('arg2')
        self.assertEqual(parser._convert_type('arg1', '21'), 21)
        self.assertEqual(parser._convert_type('arg2', 'value2'), 'value2')

import unittest

class AgentTest_parse_arguments(unittest.TestCase):

    def test_parse_arguments_1(self):
        parser = ArgumentParser()
        result = parser.parse_arguments("python script.py --arg1=value1 -arg2 value2 --option1 -option2")
        self.assertEqual(result, (True, None))
        self.assertEqual(parser.arguments, {'arg1': 'value1', 'arg2': 'value2', 'option1': True, 'option2': True})

    def test_parse_arguments_2(self):
        parser = ArgumentParser()
        result = parser.parse_arguments("python script.py --option1 -option2")
        self.assertEqual(result, (True, None))
        self.assertIs(parser.get_argument('option1'), True)
        self.assertIs(parser.get_argument('option2'), True)

    def test_parse_arguments_3(self):
        parser = ArgumentParser()
        parser.add_argument('arg1', arg_type=int)
        result = parser.parse_arguments("python script.py --arg1=21")
        self.assertEqual(result, (True, None))
        self.assertEqual(parser.get_argument('arg1'), 21)
        self.assertIsInstance(parser.get_argument('arg1'), int)

    def test_parse_arguments_4(self):
        parser = ArgumentParser()
        parser.add_argument('arg1', True)
        parser.add_argument('arg2', True)
        result = parser.parse_arguments("python script.py --arg1=value1")
        self.assertEqual(result[0], False)
        self.assertEqual(result[1], {'arg2'})

    def test_parse_arguments_5(self):
        parser = ArgumentParser()
        parser.add_argument('arg1', True)
        parser.add_argument('arg2', True)
        parser.add_argument('arg3', True)
        result = parser.parse_arguments("python script.py -arg2 value2")
        self.assertEqual(result[0], False)
        self.assertIsInstance(result[1], set)
        self.assertEqual(result[1], {'arg1', 'arg3'})