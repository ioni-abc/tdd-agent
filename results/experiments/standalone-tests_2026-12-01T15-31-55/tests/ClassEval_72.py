import unittest


import unittest

import re

class AgentTest_match(unittest.TestCase):

    def setUp(self):
        self.ru = RegexUtils()
        self.phone_pattern = r'\b\d{3}-\d{3}-\d{4}\b'

    def test_match_1(self):
        self.assertTrue(self.ru.match(self.phone_pattern, "123-456-7890"))

    def test_match_2(self):
        self.assertFalse(self.ru.match(self.phone_pattern, "abc-def-ghij"))

    def test_match_3(self):
        self.assertFalse(self.ru.match(self.phone_pattern, "123-456-789"))

    def test_match_4(self):
        result = self.ru.match(self.phone_pattern, "123-456-7890")
        self.assertIsInstance(result, bool)
        self.assertIs(result, True)
        result_false = self.ru.match(self.phone_pattern, "not a phone")
        self.assertIsInstance(result_false, bool)
        self.assertIs(result_false, False)

    def test_match_5(self):
        email_pattern = r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'
        self.assertTrue(self.ru.match(email_pattern, "abcdefg@163.com"))
        self.assertFalse(self.ru.match(email_pattern, ""))

import unittest

import unittest

import re

class AgentTest_findall(unittest.TestCase):

    def setUp(self):
        self.ru = RegexUtils()
        self.phone_pattern = r'\b\d{3}-\d{3}-\d{4}\b'
        self.email_pattern = r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'

    def test_findall_1(self):
        text = "123-456-7890 abiguygusu 876-286-9876 kjgufwycs 987-762-9767"
        result = self.ru.findall(self.phone_pattern, text)
        self.assertEqual(result, ['123-456-7890', '876-286-9876', '987-762-9767'])

    def test_findall_2(self):
        result = self.ru.findall(self.phone_pattern, "123-456-7890 abiguygusu 876-286-9876")
        self.assertIsInstance(result, list)
        for item in result:
            self.assertIsInstance(item, str)

    def test_findall_3(self):
        text = "abcdefg@163.com ygusyfysy@126.com wljduyuv@qq.com"
        result = self.ru.findall(self.email_pattern, text)
        self.assertEqual(result, ['abcdefg@163.com', 'ygusyfysy@126.com', 'wljduyuv@qq.com'])

    def test_findall_4(self):
        result = self.ru.findall(self.phone_pattern, "no phone numbers here")
        self.assertEqual(result, [])

    def test_findall_5(self):
        result = self.ru.findall(self.phone_pattern, "123-456-7890")
        self.assertEqual(result, ['123-456-7890'])
        self.assertEqual(len(result), 1)

import unittest

class AgentTest_split(unittest.TestCase):

    def setUp(self):
        self.ru = RegexUtils()
        self.phone_pattern = r'\b\d{3}-\d{3}-\d{4}\b'

    def test_split_1(self):
        text = "123-456-7890 abiguygusu 876-286-9876 kjgufwycs 987-762-9767"
        result = self.ru.split(self.phone_pattern, text)
        self.assertEqual(result, ['', ' abiguygusu ', ' kjgufwycs ', ''])

    def test_split_2(self):
        result = self.ru.split(self.phone_pattern, "123-456-7890 abiguygusu 876-286-9876")
        self.assertIsInstance(result, list)
        for item in result:
            self.assertIsInstance(item, str)

    def test_split_3(self):
        result = self.ru.split(r',', "apple,banana,cherry")
        self.assertEqual(result, ['apple', 'banana', 'cherry'])

    def test_split_4(self):
        result = self.ru.split(self.phone_pattern, "no phone numbers here")
        self.assertEqual(result, ["no phone numbers here"])

    def test_split_5(self):
        result = self.ru.split(r'\s+', "one  two\tthree")
        self.assertEqual(result, ['one', 'two', 'three'])

import unittest

class AgentTest_sub(unittest.TestCase):

    def setUp(self):
        self.ru = RegexUtils()
        self.phone_pattern = r'\b\d{3}-\d{3}-\d{4}\b'
        self.email_pattern = r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'

    def test_sub_1(self):
        text = "123-456-7890 abiguygusu 876-286-9876 kjgufwycs 987-762-9767"
        result = self.ru.sub(self.phone_pattern, 'phone num', text)
        self.assertEqual(result, 'phone num abiguygusu phone num kjgufwycs phone num')

    def test_sub_2(self):
        text = "no phone numbers here"
        result = self.ru.sub(self.phone_pattern, 'phone num', text)
        self.assertEqual(result, "no phone numbers here")

    def test_sub_3(self):
        result = self.ru.sub(self.phone_pattern, 'phone num', "123-456-7890 abiguygusu 876-286-9876")
        self.assertIsInstance(result, str)

    def test_sub_4(self):
        text = "contact abcdefg@163.com or ygusyfysy@126.com today"
        result = self.ru.sub(self.email_pattern, '[EMAIL]', text)
        self.assertEqual(result, 'contact [EMAIL] or [EMAIL] today')

    def test_sub_5(self):
        result = self.ru.sub(r',', '', "apple,banana,cherry")
        self.assertEqual(result, 'applebananacherry')

import unittest

import re

class AgentTest_generate_email_pattern(unittest.TestCase):

    def setUp(self):
        self.ru = RegexUtils()

    def test_generate_email_pattern_1(self):
        pattern = self.ru.generate_email_pattern()
        self.assertIsInstance(pattern, str)
        self.assertTrue(len(pattern) > 0)

    def test_generate_email_pattern_2(self):
        pattern = self.ru.generate_email_pattern()
        text = "abcdefg@163.com ygusyfysy@126.com wljduyuv@qq.com"
        result = re.findall(pattern, text)
        self.assertEqual(result, ['abcdefg@163.com', 'ygusyfysy@126.com', 'wljduyuv@qq.com'])

    def test_generate_email_pattern_3(self):
        pattern = self.ru.generate_email_pattern()
        self.assertIsNotNone(re.search(pattern, "abcdefg@163.com"))

    def test_generate_email_pattern_4(self):
        pattern = self.ru.generate_email_pattern()
        self.assertIsNone(re.search(pattern, "no email here"))

    def test_generate_email_pattern_5(self):
        pattern = self.ru.generate_email_pattern()
        text = "contact abcdefg@163.com or ygusyfysy@126.com today"
        result = re.findall(pattern, text)
        self.assertEqual(result, ['abcdefg@163.com', 'ygusyfysy@126.com'])

import unittest

import re

class AgentTest_generate_phone_number_pattern(unittest.TestCase):

    def setUp(self):
        self.ru = RegexUtils()

    def test_generate_phone_number_pattern_1(self):
        pattern = self.ru.generate_phone_number_pattern()
        self.assertIsInstance(pattern, str)
        self.assertTrue(len(pattern) > 0)

    def test_generate_phone_number_pattern_2(self):
        pattern = self.ru.generate_phone_number_pattern()
        self.assertIsNotNone(re.search(pattern, "123-456-7890"))

    def test_generate_phone_number_pattern_3(self):
        pattern = self.ru.generate_phone_number_pattern()
        text = "123-456-7890 abiguygusu 876-286-9876 kjgufwycs 987-762-9767"
        result = re.findall(pattern, text)
        self.assertEqual(result, ['123-456-7890', '876-286-9876', '987-762-9767'])

    def test_generate_phone_number_pattern_4(self):
        pattern = self.ru.generate_phone_number_pattern()
        self.assertIsNone(re.search(pattern, "123-456-789"))
        self.assertIsNone(re.search(pattern, "abc-def-ghij"))

    def test_generate_phone_number_pattern_5(self):
        pattern = self.ru.generate_phone_number_pattern()
        self.assertIsNone(re.search(pattern, "no phone numbers here"))
        self.assertEqual(re.findall(pattern, "no phone numbers here"), [])

import unittest

import re

class AgentTest_generate_split_sentences_pattern(unittest.TestCase):

    def setUp(self):
        self.ru = RegexUtils()

    def test_generate_split_sentences_pattern_1(self):
        pattern = self.ru.generate_split_sentences_pattern()
        self.assertIsInstance(pattern, str)
        self.assertTrue(len(pattern) > 0)

    def test_generate_split_sentences_pattern_2(self):
        pattern = self.ru.generate_split_sentences_pattern()
        result = re.split(pattern, "Aaa. Bbbb? Ccc!")
        self.assertEqual(result, ['Aaa', 'Bbbb', 'Ccc!'])

    def test_generate_split_sentences_pattern_3(self):
        pattern = self.ru.generate_split_sentences_pattern()
        result = re.findall(pattern, "Aaa. Bbbb? Ccc!")
        self.assertEqual(result, ['. ', '? '])

    def test_generate_split_sentences_pattern_4(self):
        pattern = self.ru.generate_split_sentences_pattern()
        text = "Aaa. bbbb? ccc"
        result = re.split(pattern, text)
        self.assertEqual(result, [text])

    def test_generate_split_sentences_pattern_5(self):
        pattern = self.ru.generate_split_sentences_pattern()
        self.assertEqual(re.split(pattern, "Aaa.  Bbbb"), ['Aaa', 'Bbbb'])
        self.assertIsNone(re.search(pattern, "Aaa.Bbbb"))

import unittest

class AgentTest_split_sentences(unittest.TestCase):

    def setUp(self):
        self.ru = RegexUtils()

    def test_split_sentences_1(self):
        result = self.ru.split_sentences("Aaa. Bbbb? Ccc!")
        self.assertEqual(result, ['Aaa', 'Bbbb', 'Ccc!'])

    def test_split_sentences_2(self):
        result = self.ru.split_sentences("Aaa. Bbbb? Ccc!")
        self.assertIsInstance(result, list)
        for item in result:
            self.assertIsInstance(item, str)

    def test_split_sentences_3(self):
        result = self.ru.split_sentences("Wow! Really? Yes.")
        self.assertEqual(result, ['Wow', 'Really', 'Yes.'])

    def test_split_sentences_4(self):
        result = self.ru.split_sentences("Hello world")
        self.assertEqual(result, ['Hello world'])

    def test_split_sentences_5(self):
        result = self.ru.split_sentences("Hello there. How are you?")
        self.assertEqual(result, ['Hello there', 'How are you?'])

import unittest

import re

class AgentTest_validate_phone_number(unittest.TestCase):

    def setUp(self):
        self.ru = RegexUtils()

    def test_validate_phone_number_1(self):
        self.assertTrue(self.ru.validate_phone_number("123-456-7890"))

    def test_validate_phone_number_2(self):
        self.assertFalse(self.ru.validate_phone_number("abc-def-ghij"))

    def test_validate_phone_number_3(self):
        self.assertFalse(self.ru.validate_phone_number("123-456-789"))

    def test_validate_phone_number_4(self):
        result = self.ru.validate_phone_number("123-456-7890")
        self.assertIsInstance(result, bool)
        self.assertIs(result, True)
        result_false = self.ru.validate_phone_number("not a phone")
        self.assertIsInstance(result_false, bool)
        self.assertIs(result_false, False)

    def test_validate_phone_number_5(self):
        self.assertFalse(self.ru.validate_phone_number("1234-567-890"))
        self.assertFalse(self.ru.validate_phone_number(""))
        self.assertTrue(self.ru.validate_phone_number("987-762-9767"))

import unittest

class AgentTest_extract_email(unittest.TestCase):

    def setUp(self):
        self.ru = RegexUtils()

    def test_extract_email_1(self):
        result = self.ru.extract_email("abcdefg@163.com ygusyfysy@126.com wljduyuv@qq.com")
        self.assertEqual(result, ['abcdefg@163.com', 'ygusyfysy@126.com', 'wljduyuv@qq.com'])

    def test_extract_email_2(self):
        result = self.ru.extract_email("abcdefg@163.com ygusyfysy@126.com wljduyuv@qq.com")
        self.assertIsInstance(result, list)
        for item in result:
            self.assertIsInstance(item, str)

    def test_extract_email_3(self):
        result = self.ru.extract_email("no email addresses in this sentence")
        self.assertEqual(result, [])

    def test_extract_email_4(self):
        result = self.ru.extract_email("contact abcdefg@163.com for details")
        self.assertEqual(result, ['abcdefg@163.com'])
        self.assertEqual(len(result), 1)

    def test_extract_email_5(self):
        result = self.ru.extract_email("")
        self.assertEqual(result, [])