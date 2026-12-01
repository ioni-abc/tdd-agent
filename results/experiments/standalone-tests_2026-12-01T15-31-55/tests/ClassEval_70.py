import unittest


import unittest

from typing import Any

class AgentTest__validate_name(unittest.TestCase):

    def _make_person(self) -> PersonRequest:
        return PersonRequest("Alice", "Woman", "12345678901")

    def test__validate_name_1(self):
        person = self._make_person()
        self.assertIsNone(person._validate_name(""))

    def test__validate_name_2(self):
        person = self._make_person()
        name = "A" * 34
        self.assertIsNone(person._validate_name(name))

    def test__validate_name_3(self):
        person = self._make_person()
        name = "B" * 33
        self.assertEqual(person._validate_name(name), name)

    def test__validate_name_4(self):
        person = self._make_person()
        name = "Alice Smith"
        self.assertEqual(person._validate_name(name), "Alice Smith")

    def test__validate_name_5(self):
        person = self._make_person()
        self.assertEqual(person._validate_name("X"), "X")

class AgentTest__validate_sex(unittest.TestCase):

    def _make_person(self) -> PersonRequest:
        return PersonRequest("Alice", "Woman", "12345678901")

    def test__validate_sex_1(self):
        person = self._make_person()
        self.assertEqual(person._validate_sex("Man"), "Man")

    def test__validate_sex_2(self):
        person = self._make_person()
        self.assertEqual(person._validate_sex("Woman"), "Woman")

    def test__validate_sex_3(self):
        person = self._make_person()
        self.assertEqual(person._validate_sex("UGM"), "UGM")

    def test__validate_sex_4(self):
        person = self._make_person()
        self.assertIsNone(person._validate_sex(""))

    def test__validate_sex_5(self):
        person = self._make_person()
        self.assertIsNone(person._validate_sex("Other"))

import unittest

from typing import Any

class AgentTest__validate_phoneNumber(unittest.TestCase):

    def _make_person(self) -> PersonRequest:
        return PersonRequest("Alice", "Woman", "12345678901")

    def test__validate_phoneNumber_1(self):
        person = self._make_person()
        self.assertIsNone(person._validate_phoneNumber(""))

    def test__validate_phoneNumber_2(self):
        person = self._make_person()
        self.assertIsNone(person._validate_phoneNumber("1234567890"))

    def test__validate_phoneNumber_3(self):
        person = self._make_person()
        self.assertIsNone(person._validate_phoneNumber("123456789012"))

    def test__validate_phoneNumber_4(self):
        person = self._make_person()
        self.assertEqual(person._validate_phoneNumber("12345678901"), "12345678901")

    def test__validate_phoneNumber_5(self):
        person = self._make_person()
        self.assertIsNone(person._validate_phoneNumber("1234567890A"))