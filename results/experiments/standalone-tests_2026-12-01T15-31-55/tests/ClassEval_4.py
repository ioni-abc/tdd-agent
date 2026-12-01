import unittest


import unittest

class AgentTest_add_student(unittest.TestCase):

    def setUp(self):
        self.system = AssessmentSystem()

    def test_add_student_1(self):
        # Spec example: adding one student stores the full record in students.
        self.system.add_student('student 1', 3, 'SE')
        self.assertEqual(
            self.system.students,
            {'student 1': {'name': 'student 1', 'grade': 3, 'major': 'SE', 'courses': {}}}
        )

    def test_add_student_2(self):
        # A new system starts with no students; adding one student creates exactly one entry.
        self.assertEqual(self.system.students, {})
        self.system.add_student('student 1', 3, 'SE')
        self.assertEqual(len(self.system.students), 1)
        self.assertIn('student 1', self.system.students)

    def test_add_student_3(self):
        # The new student's record starts with an empty courses dict.
        self.system.add_student('student 1', 3, 'SE')
        self.assertEqual(self.system.students['student 1']['courses'], {})

    def test_add_student_4(self):
        # The stored record keeps the given name, grade and major as separate fields.
        self.system.add_student('Alice', 2, 'Math')
        record = self.system.students['Alice']
        self.assertEqual(record['name'], 'Alice')
        self.assertEqual(record['grade'], 2)
        self.assertEqual(record['major'], 'Math')

    def test_add_student_5(self):
        # Several students are each stored under their own name without affecting one another.
        self.system.add_student('student 1', 3, 'SE')
        self.system.add_student('student 2', 2, 'CS')
        self.assertEqual(
            self.system.students,
            {
                'student 1': {'name': 'student 1', 'grade': 3, 'major': 'SE', 'courses': {}},
                'student 2': {'name': 'student 2', 'grade': 2, 'major': 'CS', 'courses': {}},
            }
        )

import unittest

class AgentTest_add_course_score(unittest.TestCase):

    def setUp(self):
        self.system = AssessmentSystem()

    def test_add_course_score_1(self):
        # Spec example: adding a course score stores it in the student's courses dict.
        self.system.add_student('student 1', 3, 'SE')
        self.system.add_course_score('student 1', 'math', 94)
        self.assertEqual(
            self.system.students,
            {'student 1': {'name': 'student 1', 'grade': 3, 'major': 'SE', 'courses': {'math': 94}}}
        )

    def test_add_course_score_2(self):
        # Several different courses for the same student accumulate in its courses dict.
        self.system.add_student('student 1', 3, 'SE')
        self.system.add_course_score('student 1', 'math', 94)
        self.system.add_course_score('student 1', 'Computer Network', 92)
        self.assertEqual(
            self.system.students['student 1']['courses'],
            {'math': 94, 'Computer Network': 92}
        )

    def test_add_course_score_3(self):
        # A score is recorded only for the named student, not for other students.
        self.system.add_student('student 1', 3, 'SE')
        self.system.add_student('student 2', 2, 'CS')
        self.system.add_course_score('student 1', 'math', 94)
        self.assertEqual(self.system.students['student 1']['courses'], {'math': 94})
        self.assertEqual(self.system.students['student 2']['courses'], {})

    def test_add_course_score_4(self):
        # Adding a course score leaves the student's name, grade and major unchanged.
        self.system.add_student('Alice', 2, 'Math')
        self.system.add_course_score('Alice', 'Society', 59)
        record = self.system.students['Alice']
        self.assertEqual(record['name'], 'Alice')
        self.assertEqual(record['grade'], 2)
        self.assertEqual(record['major'], 'Math')

    def test_add_course_score_5(self):
        # The course name is used as the key and the given score is the stored value.
        self.system.add_student('student 1', 3, 'SE')
        self.system.add_course_score('student 1', 'Society', 59)
        courses = self.system.students['student 1']['courses']
        self.assertIn('Society', courses)
        self.assertEqual(courses['Society'], 59)
        self.assertEqual(len(courses), 1)

class AgentTest_get_gpa(unittest.TestCase):

    def setUp(self):
        self.system = AssessmentSystem()

    def test_get_gpa_1(self):
        # Spec example: GPA is the average of the student's course scores (94 and 92 -> 93.0).
        self.system.add_student('student 1', 3, 'SE')
        self.system.add_course_score('student 1', 'math', 94)
        self.system.add_course_score('student 1', 'Computer Network', 92)
        self.assertEqual(self.system.get_gpa('student 1'), 93.0)

    def test_get_gpa_2(self):
        # A student with no course records has no GPA, so None is returned.
        self.system.add_student('student 1', 3, 'SE')
        self.assertIsNone(self.system.get_gpa('student 1'))

    def test_get_gpa_3(self):
        # A name that is not in the students dict returns None.
        self.system.add_student('student 1', 3, 'SE')
        self.system.add_course_score('student 1', 'math', 94)
        self.assertIsNone(self.system.get_gpa('unknown student'))

    def test_get_gpa_4(self):
        # With a single course, the average is that score, returned as a float.
        self.system.add_student('Alice', 2, 'Math')
        self.system.add_course_score('Alice', 'Society', 80)
        result = self.system.get_gpa('Alice')
        self.assertIsInstance(result, float)
        self.assertEqual(result, 80.0)

    def test_get_gpa_5(self):
        # With three courses, the GPA is the mean of all three scores (60 + 70 + 81) / 3.
        self.system.add_student('student 1', 3, 'SE')
        self.system.add_course_score('student 1', 'math', 60)
        self.system.add_course_score('student 1', 'Computer Network', 70)
        self.system.add_course_score('student 1', 'Society', 81)
        self.assertAlmostEqual(self.system.get_gpa('student 1'), (60 + 70 + 81) / 3)

import unittest

class AgentTest_get_all_students_with_fail_course(unittest.TestCase):

    def setUp(self):
        self.system = AssessmentSystem()

    def test_get_all_students_with_fail_course_1(self):
        # Spec example: a student with a score of 59 (below 60) is returned.
        self.system.add_student('student 1', 3, 'SE')
        self.system.add_course_score('student 1', 'Society', 59)
        self.assertEqual(self.system.get_all_students_with_fail_course(), ['student 1'])

    def test_get_all_students_with_fail_course_2(self):
        # With no students in the system, the result is an empty list.
        self.assertEqual(self.system.get_all_students_with_fail_course(), [])

    def test_get_all_students_with_fail_course_3(self):
        # Students whose scores are all 60 or above, or who have no courses, are not failing.
        self.system.add_student('student 1', 3, 'SE')
        self.system.add_course_score('student 1', 'math', 60)
        self.system.add_course_score('student 1', 'Society', 95)
        self.system.add_student('student 2', 2, 'CS')
        self.assertEqual(self.system.get_all_students_with_fail_course(), [])

    def test_get_all_students_with_fail_course_4(self):
        # A student with one failing score is returned even if other scores pass;
        # a student whose scores all pass is not returned.
        self.system.add_student('student 1', 3, 'SE')
        self.system.add_course_score('student 1', 'math', 94)
        self.system.add_course_score('student 1', 'Society', 45)
        self.system.add_student('student 2', 2, 'CS')
        self.system.add_course_score('student 2', 'math', 88)
        result = self.system.get_all_students_with_fail_course()
        self.assertIsInstance(result, list)
        self.assertEqual(result, ['student 1'])

    def test_get_all_students_with_fail_course_5(self):
        # Several students with failing scores are all returned, each name once,
        # and the names are strings; order is not significant.
        self.system.add_student('student 1', 3, 'SE')
        self.system.add_course_score('student 1', 'math', 59)
        self.system.add_student('student 2', 2, 'CS')
        self.system.add_course_score('student 2', 'math', 90)
        self.system.add_course_score('student 2', 'Society', 0)
        self.system.add_student('student 3', 1, 'Math')
        self.system.add_course_score('student 3', 'Society', 75)
        result = self.system.get_all_students_with_fail_course()
        self.assertCountEqual(result, ['student 1', 'student 2'])
        self.assertEqual(len(result), 2)
        for name in result:
            self.assertIsInstance(name, str)

import unittest

class AgentTest_get_course_average(unittest.TestCase):

    def setUp(self):
        self.system = AssessmentSystem()

    def test_get_course_average_1(self):
        # Spec: with one student holding a score for the course, the average is that score, as a float.
        self.system.add_student('student 1', 3, 'SE')
        self.system.add_course_score('student 1', 'math', 94)
        result = self.system.get_course_average('math')
        self.assertIsInstance(result, float)
        self.assertEqual(result, 94.0)

    def test_get_course_average_2(self):
        # Spec: the average of the course is taken across all students who have a score for it.
        self.system.add_student('student 1', 3, 'SE')
        self.system.add_student('student 2', 2, 'CS')
        self.system.add_course_score('student 1', 'math', 94)
        self.system.add_course_score('student 2', 'math', 92)
        self.assertAlmostEqual(self.system.get_course_average('math'), 93.0)

    def test_get_course_average_3(self):
        # Spec: None is returned if nobody has a record for the course.
        self.system.add_student('student 1', 3, 'SE')
        self.system.add_course_score('student 1', 'math', 94)
        self.assertIsNone(self.system.get_course_average('Society'))

    def test_get_course_average_4(self):
        # Spec: None is returned if nobody has records at all (no students in the system).
        self.assertIsNone(self.system.get_course_average('math'))

    def test_get_course_average_5(self):
        # Spec: only students with a score for the requested course contribute to its average;
        # students who do not have that course are ignored.
        self.system.add_student('student 1', 3, 'SE')
        self.system.add_student('student 2', 2, 'CS')
        self.system.add_student('student 3', 1, 'Math')
        self.system.add_course_score('student 1', 'math', 60)
        self.system.add_course_score('student 2', 'math', 70)
        self.system.add_course_score('student 2', 'Society', 10)
        self.system.add_course_score('student 3', 'math', 81)
        self.assertAlmostEqual(self.system.get_course_average('math'), (60 + 70 + 81) / 3)
        self.assertAlmostEqual(self.system.get_course_average('Society'), 10.0)

import unittest

class AgentTest_get_top_student(unittest.TestCase):

    def setUp(self):
        self.system = AssessmentSystem()

    def test_get_top_student_1(self):
        # Spec example: student 2 has the higher GPA (97 vs 92), so student 2 is returned.
        self.system.add_student('student 1', 3, 'SE')
        self.system.add_student('student 2', 2, 'SE')
        self.system.add_course_score('student 1', 'Computer Network', 92)
        self.system.add_course_score('student 2', 'Computer Network', 97)
        self.assertEqual(self.system.get_top_student(), 'student 2')

    def test_get_top_student_2(self):
        # The result is the name (a str) of the student with the highest GPA.
        self.system.add_student('student 1', 3, 'SE')
        self.system.add_student('student 2', 2, 'SE')
        self.system.add_course_score('student 1', 'math', 70)
        self.system.add_course_score('student 2', 'math', 85)
        result = self.system.get_top_student()
        self.assertIsInstance(result, str)
        self.assertEqual(result, 'student 2')

    def test_get_top_student_3(self):
        # The GPA is the average of course scores, not the total: student 1 has the
        # larger sum (90 + 90 = 180 average 90) but student 2's average (95) is higher.
        self.system.add_student('student 1', 3, 'SE')
        self.system.add_student('student 2', 2, 'CS')
        self.system.add_course_score('student 1', 'math', 90)
        self.system.add_course_score('student 1', 'Society', 90)
        self.system.add_course_score('student 2', 'math', 95)
        self.assertEqual(self.system.get_top_student(), 'student 2')

    def test_get_top_student_4(self):
        # The top student is found regardless of the order in which students were added,
        # including when the highest GPA belongs to the last student added.
        self.system.add_student('student 1', 3, 'SE')
        self.system.add_course_score('student 1', 'math', 60)
        self.system.add_student('student 2', 2, 'CS')
        self.system.add_course_score('student 2', 'math', 75)
        self.system.add_student('student 3', 1, 'Math')
        self.system.add_course_score('student 3', 'math', 99)
        self.assertEqual(self.system.get_top_student(), 'student 3')

    def test_get_top_student_5(self):
        # The returned student's GPA, as given by get_gpa, is the maximum GPA among all students.
        self.system.add_student('student 1', 3, 'SE')
        self.system.add_course_score('student 1', 'math', 88)
        self.system.add_course_score('student 1', 'Society', 64)
        self.system.add_student('student 2', 2, 'CS')
        self.system.add_course_score('student 2', 'math', 80)
        self.system.add_course_score('student 2', 'Society', 81)
        self.system.add_student('student 3', 1, 'Math')
        self.system.add_course_score('student 3', 'math', 77)
        top = self.system.get_top_student()
        self.assertIn(top, self.system.students)
        top_gpa = self.system.get_gpa(top)
        for name in self.system.students:
            self.assertLessEqual(self.system.get_gpa(name), top_gpa)
        self.assertEqual(top, 'student 2')