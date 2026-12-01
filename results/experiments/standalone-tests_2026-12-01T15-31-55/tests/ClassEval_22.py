import unittest


import unittest

class AgentTest_register_student(unittest.TestCase):

    def test_register_student_1(self):
        system = ClassRegistrationSystem()
        student = {"name": "John", "major": "Computer Science"}
        self.assertEqual(system.register_student(student), 1)

    def test_register_student_2(self):
        system = ClassRegistrationSystem()
        student = {"name": "John", "major": "Computer Science"}
        system.register_student(student)
        self.assertEqual(system.register_student(student), 0)

    def test_register_student_3(self):
        system = ClassRegistrationSystem()
        student = {"name": "John", "major": "Computer Science"}
        system.register_student(student)
        self.assertIn(student, system.students)

    def test_register_student_4(self):
        system = ClassRegistrationSystem()
        student1 = {"name": "John", "major": "Computer Science"}
        student2 = {"name": "Alice", "major": "Mathematics"}
        self.assertEqual(system.register_student(student1), 1)
        self.assertEqual(system.register_student(student2), 1)
        self.assertIn(student1, system.students)
        self.assertIn(student2, system.students)

    def test_register_student_5(self):
        system = ClassRegistrationSystem()
        student = {"name": "John", "major": "Computer Science"}
        system.register_student(student)
        system.register_student(student)
        self.assertEqual(len(system.students), 1)

import unittest

class AgentTest_register_class(unittest.TestCase):

    def test_register_class_1(self):
        system = ClassRegistrationSystem()
        result = system.register_class(student_name="John", class_name="CS101")
        self.assertEqual(result, ["CS101"])

    def test_register_class_2(self):
        system = ClassRegistrationSystem()
        system.register_class(student_name="John", class_name="CS101")
        result = system.register_class(student_name="John", class_name="CS102")
        self.assertEqual(result, ["CS101", "CS102"])

    def test_register_class_3(self):
        system = ClassRegistrationSystem()
        system.register_class(student_name="John", class_name="CS101")
        self.assertIn("John", system.students_registration_classes)
        self.assertEqual(system.students_registration_classes["John"], ["CS101"])

    def test_register_class_4(self):
        system = ClassRegistrationSystem()
        system.register_class(student_name="John", class_name="CS101")
        result = system.register_class(student_name="Alice", class_name="MATH200")
        self.assertEqual(result, ["MATH200"])
        self.assertEqual(system.students_registration_classes["John"], ["CS101"])
        self.assertEqual(system.students_registration_classes["Alice"], ["MATH200"])

    def test_register_class_5(self):
        system = ClassRegistrationSystem()
        system.register_class(student_name="John", class_name="CS101")
        system.register_class(student_name="John", class_name="CS102")
        result = system.register_class(student_name="John", class_name="CS103")
        self.assertEqual(result, ["CS101", "CS102", "CS103"])
        self.assertEqual(len(system.students_registration_classes["John"]), 3)

import unittest

class AgentTest_get_students_by_major(unittest.TestCase):

    def test_get_students_by_major_1(self):
        system = ClassRegistrationSystem()
        system.register_student({"name": "John", "major": "Computer Science"})
        self.assertEqual(system.get_students_by_major("Computer Science"), ["John"])

    def test_get_students_by_major_2(self):
        system = ClassRegistrationSystem()
        system.register_student({"name": "John", "major": "Computer Science"})
        system.register_student({"name": "Bob", "major": "Computer Science"})
        result = system.get_students_by_major("Computer Science")
        self.assertIsInstance(result, list)
        self.assertCountEqual(result, ["John", "Bob"])

    def test_get_students_by_major_3(self):
        system = ClassRegistrationSystem()
        system.register_student({"name": "John", "major": "Computer Science"})
        system.register_student({"name": "Alice", "major": "Mathematics"})
        system.register_student({"name": "Bob", "major": "Computer Science"})
        result = system.get_students_by_major("Computer Science")
        self.assertCountEqual(result, ["John", "Bob"])
        self.assertNotIn("Alice", result)

    def test_get_students_by_major_4(self):
        system = ClassRegistrationSystem()
        system.register_student({"name": "John", "major": "Computer Science"})
        self.assertEqual(system.get_students_by_major("Mathematics"), [])

    def test_get_students_by_major_5(self):
        system = ClassRegistrationSystem()
        student = {"name": "John", "major": "Computer Science"}
        system.register_student(student)
        system.register_student(student)
        self.assertEqual(system.get_students_by_major("Computer Science"), ["John"])

import unittest

class AgentTest_get_all_major(unittest.TestCase):

    def test_get_all_major_1(self):
        system = ClassRegistrationSystem()
        system.register_student({"name": "John", "major": "Computer Science"})
        self.assertEqual(system.get_all_major(), ["Computer Science"])

    def test_get_all_major_2(self):
        system = ClassRegistrationSystem()
        system.register_student({"name": "John", "major": "Computer Science"})
        system.register_student({"name": "Alice", "major": "Mathematics"})
        result = system.get_all_major()
        self.assertCountEqual(result, ["Computer Science", "Mathematics"])

    def test_get_all_major_3(self):
        system = ClassRegistrationSystem()
        self.assertEqual(system.get_all_major(), [])

    def test_get_all_major_4(self):
        system = ClassRegistrationSystem()
        system.register_student({"name": "John", "major": "Computer Science"})
        result = system.get_all_major()
        self.assertIsInstance(result, list)

    def test_get_all_major_5(self):
        system = ClassRegistrationSystem()
        system.students = [{"name": "John", "major": "Computer Science"},
                           {"name": "Bob", "major": "Computer Science"},
                           {"name": "Alice", "major": "Mathematics"}]
        result = system.get_all_major()
        self.assertEqual(set(result), {"Computer Science", "Mathematics"})

import unittest

class AgentTest_get_most_popular_class_in_major(unittest.TestCase):

    def test_get_most_popular_class_in_major_1(self):
        system = ClassRegistrationSystem()
        system.register_student({"name": "John", "major": "Computer Science"})
        system.register_student({"name": "Bob", "major": "Computer Science"})
        system.register_class(student_name="John", class_name="Algorithms")
        system.register_class(student_name="John", class_name="Data Structures")
        system.register_class(student_name="Bob", class_name="Data Structures")
        result = system.get_most_popular_class_in_major("Computer Science")
        self.assertIsInstance(result, str)
        self.assertEqual(result, "Data Structures")

    def test_get_most_popular_class_in_major_2(self):
        system = ClassRegistrationSystem()
        system.register_student({"name": "John", "major": "Computer Science"})
        system.register_student({"name": "Bob", "major": "Computer Science"})
        system.register_student({"name": "Alice", "major": "Mathematics"})
        system.register_student({"name": "Carl", "major": "Mathematics"})
        system.register_student({"name": "Dan", "major": "Mathematics"})
        system.register_class(student_name="John", class_name="Algorithms")
        system.register_class(student_name="Bob", class_name="Algorithms")
        system.register_class(student_name="Alice", class_name="Calculus")
        system.register_class(student_name="Carl", class_name="Calculus")
        system.register_class(student_name="Dan", class_name="Calculus")
        result = system.get_most_popular_class_in_major("Computer Science")
        self.assertEqual(result, "Algorithms")

    def test_get_most_popular_class_in_major_3(self):
        system = ClassRegistrationSystem()
        system.register_student({"name": "John", "major": "Computer Science"})
        system.register_student({"name": "Bob", "major": "Computer Science"})
        system.register_student({"name": "Alice", "major": "Computer Science"})
        system.register_class(student_name="John", class_name="Algorithms")
        system.register_class(student_name="John", class_name="Data Structures")
        system.register_class(student_name="Bob", class_name="Algorithms")
        system.register_class(student_name="Bob", class_name="Data Structures")
        system.register_class(student_name="Bob", class_name="Operating Systems")
        system.register_class(student_name="Alice", class_name="Algorithms")
        result = system.get_most_popular_class_in_major("Computer Science")
        self.assertEqual(result, "Algorithms")

    def test_get_most_popular_class_in_major_4(self):
        system = ClassRegistrationSystem()
        system.register_student({"name": "John", "major": "Computer Science"})
        system.register_student({"name": "Bob", "major": "Computer Science"})
        system.register_student({"name": "Alice", "major": "Computer Science"})
        system.register_class(student_name="John", class_name="Algorithms")
        system.register_class(student_name="John", class_name="Data Structures")
        system.register_class(student_name="Bob", class_name="Data Structures")
        result = system.get_most_popular_class_in_major("Computer Science")
        self.assertEqual(result, "Data Structures")

    def test_get_most_popular_class_in_major_5(self):
        system = ClassRegistrationSystem()
        system.register_student({"name": "John", "major": "Computer Science"})
        system.register_student({"name": "Bob", "major": "Computer Science"})
        system.register_student({"name": "Alice", "major": "Computer Science"})
        system.register_class(student_name="John", class_name="Algorithms")
        system.register_class(student_name="John", class_name="Data Structures")
        system.register_class(student_name="Bob", class_name="Data Structures")
        system.register_class(student_name="Bob", class_name="Operating Systems")
        system.register_class(student_name="Bob", class_name="Compilers")
        system.register_class(student_name="Alice", class_name="Operating Systems")
        system.register_class(student_name="Alice", class_name="Compilers")
        result = system.get_most_popular_class_in_major("Computer Science")
        self.assertEqual(result, "Data Structures")