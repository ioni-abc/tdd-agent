import unittest


import unittest

import re

import datetime

class AgentTest_get_current_time(unittest.TestCase):

    def test_get_current_time_1(self):
        timeutils = TimeUtils()
        result = timeutils.get_current_time()
        self.assertIsInstance(result, str)

    def test_get_current_time_2(self):
        timeutils = TimeUtils()
        result = timeutils.get_current_time()
        self.assertRegex(result, r'^\d{2}:\d{2}:\d{2}$')

    def test_get_current_time_3(self):
        timeutils = TimeUtils()
        result = timeutils.get_current_time()
        parsed = datetime.datetime.strptime(result, '%H:%M:%S')
        self.assertIsInstance(parsed, datetime.datetime)

    def test_get_current_time_4(self):
        timeutils = TimeUtils()
        before = datetime.datetime.now().replace(microsecond=0).time()
        result = timeutils.get_current_time()
        after = datetime.datetime.now().time()
        returned = datetime.datetime.strptime(result, '%H:%M:%S').time()
        self.assertLessEqual(before, returned)
        self.assertLessEqual(returned, after)

    def test_get_current_time_5(self):
        timeutils = TimeUtils()
        first = datetime.datetime.strptime(timeutils.get_current_time(), '%H:%M:%S').time()
        second = datetime.datetime.strptime(timeutils.get_current_time(), '%H:%M:%S').time()
        self.assertLessEqual(first, second)

import unittest

import unittest

import re

import datetime

class AgentTest_get_current_date(unittest.TestCase):

    def test_get_current_date_1(self):
        timeutils = TimeUtils()
        result = timeutils.get_current_date()
        self.assertIsInstance(result, str)

    def test_get_current_date_2(self):
        timeutils = TimeUtils()
        result = timeutils.get_current_date()
        self.assertRegex(result, r'^\d{4}-\d{2}-\d{2}$')

    def test_get_current_date_3(self):
        timeutils = TimeUtils()
        result = timeutils.get_current_date()
        parsed = datetime.datetime.strptime(result, '%Y-%m-%d')
        self.assertIsInstance(parsed, datetime.datetime)

    def test_get_current_date_4(self):
        timeutils = TimeUtils()
        before = datetime.datetime.now().date()
        result = timeutils.get_current_date()
        after = datetime.datetime.now().date()
        returned = datetime.datetime.strptime(result, '%Y-%m-%d').date()
        self.assertLessEqual(before, returned)
        self.assertLessEqual(returned, after)

    def test_get_current_date_5(self):
        timeutils = TimeUtils()
        result = timeutils.get_current_date()
        parsed = datetime.datetime.strptime(result, '%Y-%m-%d')
        self.assertEqual(parsed.strftime('%Y-%m-%d'), result)

import unittest

import re

import datetime

class AgentTest_add_seconds(unittest.TestCase):

    def _allowed_results(self, before, after, seconds):
        # Every HH:MM:SS string that add_seconds(seconds) may legitimately return
        # when called at some moment between `before` and `after`.
        allowed = set()
        cur = before.replace(microsecond=0)
        end = after.replace(microsecond=0)
        while cur <= end:
            allowed.add((cur + datetime.timedelta(seconds=seconds)).strftime('%H:%M:%S'))
            cur += datetime.timedelta(seconds=1)
        return allowed

    def test_add_seconds_1(self):
        timeutils = TimeUtils()
        result = timeutils.add_seconds(600)
        self.assertIsInstance(result, str)

    def test_add_seconds_2(self):
        timeutils = TimeUtils()
        result = timeutils.add_seconds(600)
        self.assertRegex(result, r'^\d{2}:\d{2}:\d{2}$')

    def test_add_seconds_3(self):
        timeutils = TimeUtils()
        before = datetime.datetime.now()
        result = timeutils.add_seconds(0)
        after = datetime.datetime.now()
        allowed = self._allowed_results(before, after, 0)
        self.assertIn(result, allowed)

    def test_add_seconds_4(self):
        timeutils = TimeUtils()
        before = datetime.datetime.now()
        result = timeutils.add_seconds(600)
        after = datetime.datetime.now()
        allowed = self._allowed_results(before, after, 600)
        self.assertIn(result, allowed)

    def test_add_seconds_5(self):
        timeutils = TimeUtils()
        before = datetime.datetime.now()
        result = timeutils.add_seconds(3661)
        after = datetime.datetime.now()
        allowed = self._allowed_results(before, after, 3661)
        self.assertIn(result, allowed)

import datetime

class AgentTest_string_to_datetime(unittest.TestCase):

    def test_string_to_datetime_1(self):
        timeutils = TimeUtils()
        result = timeutils.string_to_datetime("2001-7-18 1:1:1")
        self.assertIsInstance(result, datetime.datetime)

    def test_string_to_datetime_2(self):
        timeutils = TimeUtils()
        result = timeutils.string_to_datetime("2001-7-18 1:1:1")
        self.assertEqual(result, datetime.datetime(2001, 7, 18, 1, 1, 1))

    def test_string_to_datetime_3(self):
        timeutils = TimeUtils()
        result = timeutils.string_to_datetime("2001-07-18 01:01:01")
        self.assertEqual(result, datetime.datetime(2001, 7, 18, 1, 1, 1))

    def test_string_to_datetime_4(self):
        timeutils = TimeUtils()
        result = timeutils.string_to_datetime("2023-06-14 19:30:03")
        self.assertEqual(result, datetime.datetime(2023, 6, 14, 19, 30, 3))

    def test_string_to_datetime_5(self):
        timeutils = TimeUtils()
        result = timeutils.string_to_datetime("1999-12-31 23:59:59")
        self.assertEqual(result.year, 1999)
        self.assertEqual(result.month, 12)
        self.assertEqual(result.day, 31)
        self.assertEqual(result.hour, 23)
        self.assertEqual(result.minute, 59)
        self.assertEqual(result.second, 59)

import datetime

import re

import unittest

class AgentTest_datetime_to_string(unittest.TestCase):

    def test_datetime_to_string_1(self):
        timeutils = TimeUtils()
        result = timeutils.datetime_to_string(datetime.datetime(2023, 6, 14, 19, 30, 3))
        self.assertIsInstance(result, str)

    def test_datetime_to_string_2(self):
        timeutils = TimeUtils()
        result = timeutils.datetime_to_string(datetime.datetime(2023, 6, 14, 19, 30, 3))
        self.assertEqual(result, "2023-06-14 19:30:03")

    def test_datetime_to_string_3(self):
        timeutils = TimeUtils()
        result = timeutils.datetime_to_string(datetime.datetime(2001, 7, 18, 1, 1, 1))
        self.assertEqual(result, "2001-07-18 01:01:01")

    def test_datetime_to_string_4(self):
        timeutils = TimeUtils()
        result = timeutils.datetime_to_string(datetime.datetime(2000, 1, 1, 0, 0, 0))
        self.assertEqual(result, "2000-01-01 00:00:00")

    def test_datetime_to_string_5(self):
        timeutils = TimeUtils()
        result = timeutils.datetime_to_string(timeutils.datetime)
        self.assertRegex(result, r'^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}$')
        parsed = datetime.datetime.strptime(result, '%Y-%m-%d %H:%M:%S')
        self.assertEqual(parsed, timeutils.datetime.replace(microsecond=0))

import unittest

import datetime

class AgentTest_get_minutes(unittest.TestCase):

    def test_get_minutes_1(self):
        timeutils = TimeUtils()
        result = timeutils.get_minutes("2001-7-18 1:1:1", "2001-7-18 2:1:1")
        self.assertIsInstance(result, int)

    def test_get_minutes_2(self):
        timeutils = TimeUtils()
        result = timeutils.get_minutes("2001-7-18 1:1:1", "2001-7-18 2:1:1")
        self.assertEqual(result, 60)

    def test_get_minutes_3(self):
        timeutils = TimeUtils()
        result = timeutils.get_minutes("2023-06-14 19:30:03", "2023-06-14 19:30:03")
        self.assertEqual(result, 0)

    def test_get_minutes_4(self):
        timeutils = TimeUtils()
        # 89 seconds is about 1.48 minutes, which rounds down to 1
        result = timeutils.get_minutes("2001-07-18 01:00:00", "2001-07-18 01:01:29")
        self.assertEqual(result, 1)

    def test_get_minutes_5(self):
        timeutils = TimeUtils()
        # 100 seconds is about 1.67 minutes, which rounds up to 2
        result = timeutils.get_minutes("2001-07-18 01:00:00", "2001-07-18 01:01:40")
        self.assertEqual(result, 2)

import datetime

import re

class AgentTest_get_format_time(unittest.TestCase):

    def test_get_format_time_1(self):
        timeutils = TimeUtils()
        result = timeutils.get_format_time(2001, 7, 18, 1, 1, 1)
        self.assertIsInstance(result, str)

    def test_get_format_time_2(self):
        timeutils = TimeUtils()
        result = timeutils.get_format_time(2001, 7, 18, 1, 1, 1)
        self.assertEqual(result, "2001-07-18 01:01:01")

    def test_get_format_time_3(self):
        timeutils = TimeUtils()
        result = timeutils.get_format_time(2023, 12, 31, 23, 59, 58)
        self.assertEqual(result, "2023-12-31 23:59:58")

    def test_get_format_time_4(self):
        timeutils = TimeUtils()
        result = timeutils.get_format_time(2000, 1, 9, 0, 5, 7)
        self.assertRegex(result, r'^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}$')
        self.assertEqual(result, "2000-01-09 00:05:07")

    def test_get_format_time_5(self):
        timeutils = TimeUtils()
        result = timeutils.get_format_time(2023, 6, 14, 19, 30, 3)
        parsed = datetime.datetime.strptime(result, '%Y-%m-%d %H:%M:%S')
        self.assertEqual(parsed, datetime.datetime(2023, 6, 14, 19, 30, 3))