import unittest


import unittest

from datetime import datetime

class AgentTest_add_event(unittest.TestCase):

    def test_add_event_1(self):
        calendar = CalendarUtil()
        event = {'date': datetime(2023, 1, 1, 0, 0), 'start_time': datetime(2023, 1, 1, 0, 0), 'end_time': datetime(2023, 1, 1, 1, 0), 'description': 'New Year'}
        calendar.add_event(event)
        self.assertEqual(calendar.events, [event])

    def test_add_event_2(self):
        calendar = CalendarUtil()
        first = {'date': datetime(2023, 1, 1, 0, 0), 'start_time': datetime(2023, 1, 1, 0, 0), 'end_time': datetime(2023, 1, 1, 1, 0), 'description': 'New Year'}
        second = {'date': datetime(2023, 1, 2, 0, 0), 'start_time': datetime(2023, 1, 2, 9, 0), 'end_time': datetime(2023, 1, 2, 10, 0), 'description': 'Meeting'}
        calendar.add_event(first)
        calendar.add_event(second)
        self.assertEqual(len(calendar.events), 2)
        self.assertEqual(calendar.events[0], first)
        self.assertEqual(calendar.events[1], second)

    def test_add_event_3(self):
        calendar = CalendarUtil()
        event = {'date': datetime(2023, 1, 1, 0, 0), 'start_time': datetime(2023, 1, 1, 0, 0), 'end_time': datetime(2023, 1, 1, 23, 0), 'description': 'New Year'}
        calendar.add_event(event)
        stored = calendar.events[0]
        self.assertEqual(stored['date'], datetime(2023, 1, 1, 0, 0))
        self.assertEqual(stored['start_time'], datetime(2023, 1, 1, 0, 0))
        self.assertEqual(stored['end_time'], datetime(2023, 1, 1, 23, 0))
        self.assertEqual(stored['description'], 'New Year')

    def test_add_event_4(self):
        calendar = CalendarUtil()
        event = {'date': datetime(2023, 1, 2, 0, 0), 'end_time': datetime(2023, 1, 2, 1, 0), 'description': 'New Year 2'}
        calendar.add_event(event)
        self.assertEqual(calendar.events, [{'date': datetime(2023, 1, 2, 0, 0), 'end_time': datetime(2023, 1, 2, 1, 0), 'description': 'New Year 2'}])

    def test_add_event_5(self):
        calendar = CalendarUtil()
        existing = {'date': datetime(2023, 1, 1, 0, 0), 'start_time': datetime(2023, 1, 1, 0, 0), 'end_time': datetime(2023, 1, 1, 1, 0), 'description': 'New Year'}
        new = {'date': datetime(2023, 1, 3, 0, 0), 'start_time': datetime(2023, 1, 3, 12, 0), 'end_time': datetime(2023, 1, 3, 13, 0), 'description': 'Lunch'}
        calendar.events = [existing]
        calendar.add_event(new)
        self.assertEqual(calendar.events, [existing, new])

class AgentTest_remove_event(unittest.TestCase):

    def test_remove_event_1(self):
        calendar = CalendarUtil()
        event = {'date': datetime(2023, 1, 1, 0, 0), 'start_time': datetime(2023, 1, 1, 0, 0), 'end_time': datetime(2023, 1, 1, 1, 0), 'description': 'New Year'}
        calendar.events = [event]
        calendar.remove_event({'date': datetime(2023, 1, 1, 0, 0), 'start_time': datetime(2023, 1, 1, 0, 0), 'end_time': datetime(2023, 1, 1, 1, 0), 'description': 'New Year'})
        self.assertEqual(calendar.events, [])

    def test_remove_event_2(self):
        calendar = CalendarUtil()
        first = {'date': datetime(2023, 1, 1, 0, 0), 'start_time': datetime(2023, 1, 1, 0, 0), 'end_time': datetime(2023, 1, 1, 1, 0), 'description': 'New Year'}
        middle = {'date': datetime(2023, 1, 2, 0, 0), 'start_time': datetime(2023, 1, 2, 9, 0), 'end_time': datetime(2023, 1, 2, 10, 0), 'description': 'Meeting'}
        last = {'date': datetime(2023, 1, 3, 0, 0), 'start_time': datetime(2023, 1, 3, 12, 0), 'end_time': datetime(2023, 1, 3, 13, 0), 'description': 'Lunch'}
        calendar.events = [first, middle, last]
        calendar.remove_event(middle)
        self.assertEqual(calendar.events, [first, last])

    def test_remove_event_3(self):
        calendar = CalendarUtil()
        first = {'date': datetime(2023, 1, 1, 0, 0), 'start_time': datetime(2023, 1, 1, 0, 0), 'end_time': datetime(2023, 1, 1, 1, 0), 'description': 'New Year'}
        second = {'date': datetime(2023, 1, 2, 0, 0), 'start_time': datetime(2023, 1, 2, 9, 0), 'end_time': datetime(2023, 1, 2, 10, 0), 'description': 'Meeting'}
        calendar.events = [first, second]
        calendar.remove_event(first)
        self.assertEqual(len(calendar.events), 1)
        self.assertEqual(calendar.events[0], second)

    def test_remove_event_4(self):
        calendar = CalendarUtil()
        stored = {'date': datetime(2023, 1, 1, 0, 0), 'start_time': datetime(2023, 1, 1, 0, 0), 'end_time': datetime(2023, 1, 1, 1, 0), 'description': 'New Year'}
        calendar.events = [stored]
        equal_copy = {'date': datetime(2023, 1, 1, 0, 0), 'start_time': datetime(2023, 1, 1, 0, 0), 'end_time': datetime(2023, 1, 1, 1, 0), 'description': 'New Year'}
        calendar.remove_event(equal_copy)
        self.assertEqual(calendar.events, [])

    def test_remove_event_5(self):
        calendar = CalendarUtil()
        first = {'date': datetime(2023, 1, 1, 0, 0), 'start_time': datetime(2023, 1, 1, 0, 0), 'end_time': datetime(2023, 1, 1, 1, 0), 'description': 'New Year'}
        second = {'date': datetime(2023, 1, 2, 0, 0), 'start_time': datetime(2023, 1, 2, 9, 0), 'end_time': datetime(2023, 1, 2, 10, 0), 'description': 'Meeting'}
        third = {'date': datetime(2023, 1, 3, 0, 0), 'start_time': datetime(2023, 1, 3, 12, 0), 'end_time': datetime(2023, 1, 3, 13, 0), 'description': 'Lunch'}
        calendar.events = [first, second, third]
        calendar.remove_event(third)
        self.assertEqual(len(calendar.events), 2)
        self.assertEqual(calendar.events, [first, second])

import unittest

from datetime import datetime

class AgentTest_get_events(unittest.TestCase):

    def test_get_events_1(self):
        calendar = CalendarUtil()
        event = {'date': datetime(2023, 1, 1, 0, 0), 'start_time': datetime(2023, 1, 1, 0, 0), 'end_time': datetime(2023, 1, 1, 1, 0), 'description': 'New Year'}
        calendar.events = [event]
        self.assertEqual(calendar.get_events(datetime(2023, 1, 1, 0, 0)), [event])

    def test_get_events_2(self):
        calendar = CalendarUtil()
        calendar.events = [{'date': datetime(2023, 1, 1, 0, 0), 'start_time': datetime(2023, 1, 1, 0, 0), 'end_time': datetime(2023, 1, 1, 1, 0), 'description': 'New Year'}]
        self.assertEqual(calendar.get_events(datetime(2023, 1, 5, 0, 0)), [])

    def test_get_events_3(self):
        calendar = CalendarUtil()
        first = {'date': datetime(2023, 1, 2, 0, 0), 'start_time': datetime(2023, 1, 2, 9, 0), 'end_time': datetime(2023, 1, 2, 10, 0), 'description': 'Meeting'}
        second = {'date': datetime(2023, 1, 2, 0, 0), 'start_time': datetime(2023, 1, 2, 12, 0), 'end_time': datetime(2023, 1, 2, 13, 0), 'description': 'Lunch'}
        calendar.events = [first, second]
        result = calendar.get_events(datetime(2023, 1, 2, 0, 0))
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0], first)
        self.assertEqual(result[1], second)

    def test_get_events_4(self):
        calendar = CalendarUtil()
        jan_first = {'date': datetime(2023, 1, 1, 0, 0), 'start_time': datetime(2023, 1, 1, 0, 0), 'end_time': datetime(2023, 1, 1, 1, 0), 'description': 'New Year'}
        jan_second = {'date': datetime(2023, 1, 2, 0, 0), 'start_time': datetime(2023, 1, 2, 9, 0), 'end_time': datetime(2023, 1, 2, 10, 0), 'description': 'Meeting'}
        jan_third = {'date': datetime(2023, 1, 3, 0, 0), 'start_time': datetime(2023, 1, 3, 12, 0), 'end_time': datetime(2023, 1, 3, 13, 0), 'description': 'Lunch'}
        calendar.events = [jan_first, jan_second, jan_third]
        self.assertEqual(calendar.get_events(datetime(2023, 1, 2, 0, 0)), [jan_second])

    def test_get_events_5(self):
        calendar = CalendarUtil()
        event = {'date': datetime(2023, 1, 1, 0, 0), 'start_time': datetime(2023, 1, 1, 9, 0), 'end_time': datetime(2023, 1, 1, 10, 0), 'description': 'Breakfast'}
        calendar.events = [event]
        self.assertEqual(calendar.get_events(datetime(2023, 1, 1, 15, 30)), [event])

import unittest

from datetime import datetime

class AgentTest_is_available(unittest.TestCase):

    def test_is_available_1(self):
        calendar = CalendarUtil()
        calendar.events = [{'date': datetime(2023, 1, 1, 0, 0), 'start_time': datetime(2023, 1, 1, 0, 0), 'end_time': datetime(2023, 1, 1, 1, 0), 'description': 'New Year'}]
        self.assertFalse(calendar.is_available(datetime(2023, 1, 1, 0, 0), datetime(2023, 1, 1, 1, 0)))

    def test_is_available_2(self):
        calendar = CalendarUtil()
        self.assertTrue(calendar.is_available(datetime(2023, 1, 1, 9, 0), datetime(2023, 1, 1, 10, 0)))

    def test_is_available_3(self):
        calendar = CalendarUtil()
        calendar.events = [{'date': datetime(2023, 1, 1, 0, 0), 'start_time': datetime(2023, 1, 1, 9, 0), 'end_time': datetime(2023, 1, 1, 10, 0), 'description': 'Breakfast'}]
        self.assertTrue(calendar.is_available(datetime(2023, 1, 1, 12, 0), datetime(2023, 1, 1, 13, 0)))

    def test_is_available_4(self):
        calendar = CalendarUtil()
        calendar.events = [{'date': datetime(2023, 1, 1, 0, 0), 'start_time': datetime(2023, 1, 1, 9, 0), 'end_time': datetime(2023, 1, 1, 10, 0), 'description': 'Meeting'}]
        self.assertFalse(calendar.is_available(datetime(2023, 1, 1, 9, 30), datetime(2023, 1, 1, 10, 30)))

    def test_is_available_5(self):
        calendar = CalendarUtil()
        calendar.events = [
            {'date': datetime(2023, 1, 1, 0, 0), 'start_time': datetime(2023, 1, 1, 0, 0), 'end_time': datetime(2023, 1, 1, 23, 0), 'description': 'New Year'},
            {'date': datetime(2023, 1, 3, 0, 0), 'start_time': datetime(2023, 1, 3, 12, 0), 'end_time': datetime(2023, 1, 3, 13, 0), 'description': 'Lunch'},
        ]
        self.assertTrue(calendar.is_available(datetime(2023, 1, 2, 10, 0), datetime(2023, 1, 2, 11, 0)))

import unittest

from datetime import datetime

class AgentTest_get_available_slots(unittest.TestCase):

    def test_get_available_slots_1(self):
        calendar = CalendarUtil()
        calendar.events = [{'date': datetime(2023, 1, 1, 0, 0), 'start_time': datetime(2023, 1, 1, 0, 0), 'end_time': datetime(2023, 1, 1, 23, 0), 'description': 'New Year'}]
        self.assertEqual(calendar.get_available_slots(datetime(2023, 1, 1)), [(datetime(2023, 1, 1, 23, 0), datetime(2023, 1, 2, 0, 0))])

    def test_get_available_slots_2(self):
        calendar = CalendarUtil()
        calendar.events = [{'date': datetime(2023, 1, 1, 0, 0), 'start_time': datetime(2023, 1, 1, 0, 0), 'end_time': datetime(2023, 1, 1, 23, 0), 'description': 'New Year'}]
        result = calendar.get_available_slots(datetime(2023, 1, 1))
        self.assertIsInstance(result, list)
        self.assertEqual(len(result), 1)
        self.assertIsInstance(result[0], tuple)
        self.assertEqual(len(result[0]), 2)
        self.assertIsInstance(result[0][0], datetime)
        self.assertIsInstance(result[0][1], datetime)

    def test_get_available_slots_3(self):
        calendar = CalendarUtil()
        calendar.events = [{'date': datetime(2023, 1, 1, 0, 0), 'start_time': datetime(2023, 1, 1, 0, 0), 'end_time': datetime(2023, 1, 1, 23, 0), 'description': 'New Year'}]
        calendar.add_event({'date': datetime(2023, 1, 2, 0, 0), 'start_time': datetime(2023, 1, 2, 9, 0), 'end_time': datetime(2023, 1, 2, 10, 0), 'description': 'Meeting'})
        self.assertEqual(calendar.get_available_slots(datetime(2023, 1, 1)), [(datetime(2023, 1, 1, 23, 0), datetime(2023, 1, 2, 0, 0))])

    def test_get_available_slots_4(self):
        calendar = CalendarUtil()
        calendar.events = [{'date': datetime(2023, 1, 1, 0, 0), 'start_time': datetime(2023, 1, 1, 9, 0), 'end_time': datetime(2023, 1, 1, 10, 0), 'description': 'Meeting'}]
        result = calendar.get_available_slots(datetime(2023, 1, 1))
        self.assertTrue(len(result) >= 1)
        self.assertEqual(result[-1], (datetime(2023, 1, 1, 10, 0), datetime(2023, 1, 2, 0, 0)))

    def test_get_available_slots_5(self):
        calendar = CalendarUtil()
        calendar.events = [{'date': datetime(2023, 1, 1, 0, 0), 'start_time': datetime(2023, 1, 1, 0, 0), 'end_time': datetime(2023, 1, 1, 23, 0), 'description': 'New Year'}]
        result = calendar.get_available_slots(datetime(2023, 1, 1))
        for start, end in result:
            self.assertLess(start, end)
            self.assertEqual(start.date(), datetime(2023, 1, 1).date())

import unittest

from datetime import datetime

class AgentTest_get_upcoming_events(unittest.TestCase):

    def test_get_upcoming_events_1(self):
        calendar = CalendarUtil()
        calendar.events = [{'date': datetime(2023, 1, 1, 0, 0), 'start_time': datetime(2023, 1, 1, 0, 0), 'end_time': datetime(2023, 1, 1, 23, 0), 'description': 'New Year'}, {'date': datetime(2023, 1, 2, 0, 0), 'end_time': datetime(2023, 1, 2, 1, 0), 'description': 'New Year 2'}]
        self.assertEqual(calendar.get_upcoming_events(1), [{'date': datetime(2023, 1, 1, 0, 0), 'start_time': datetime(2023, 1, 1, 0, 0), 'end_time': datetime(2023, 1, 1, 23, 0), 'description': 'New Year'}, {'date': datetime(2023, 1, 2, 0, 0), 'end_time': datetime(2023, 1, 2, 1, 0), 'description': 'New Year 2'}])

    def test_get_upcoming_events_2(self):
        calendar = CalendarUtil()
        calendar.events = [{'date': datetime(2023, 1, 1, 0, 0), 'start_time': datetime(2023, 1, 1, 0, 0), 'end_time': datetime(2023, 1, 1, 23, 0), 'description': 'New Year'}]
        self.assertIsInstance(calendar.get_upcoming_events(1), list)

    def test_get_upcoming_events_3(self):
        calendar = CalendarUtil()
        self.assertEqual(calendar.get_upcoming_events(1), [])

    def test_get_upcoming_events_4(self):
        calendar = CalendarUtil()
        first = {'date': datetime(2023, 1, 1, 0, 0), 'start_time': datetime(2023, 1, 1, 0, 0), 'end_time': datetime(2023, 1, 1, 23, 0), 'description': 'New Year'}
        second = {'date': datetime(2023, 1, 2, 0, 0), 'end_time': datetime(2023, 1, 2, 1, 0), 'description': 'New Year 2'}
        calendar.events = [first, second]
        result = calendar.get_upcoming_events(1)
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0], first)
        self.assertEqual(result[1], second)

    def test_get_upcoming_events_5(self):
        calendar = CalendarUtil()
        event = {'date': datetime(2023, 1, 2, 0, 0), 'end_time': datetime(2023, 1, 2, 1, 0), 'description': 'New Year 2'}
        calendar.events = [event]
        result = calendar.get_upcoming_events(1)
        self.assertEqual(len(result), 1)
        self.assertNotIn('start_time', result[0])
        self.assertEqual(result[0]['description'], 'New Year 2')
        self.assertEqual(result[0]['end_time'], datetime(2023, 1, 2, 1, 0))