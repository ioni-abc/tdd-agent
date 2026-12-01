import unittest


import unittest

class AgentTest_fix_path(unittest.TestCase):

    def test_fix_path_1(self):
        # Docstring example: leading and trailing slashes are removed.
        self.assertEqual(UrlPath.fix_path('/foo/bar/'), 'foo/bar')

    def test_fix_path_2(self):
        # Only a leading slash is present.
        self.assertEqual(UrlPath.fix_path('/foo/bar'), 'foo/bar')

    def test_fix_path_3(self):
        # Only a trailing slash is present.
        self.assertEqual(UrlPath.fix_path('foo/bar/'), 'foo/bar')

    def test_fix_path_4(self):
        # No leading or trailing slashes, so the path is returned unchanged.
        self.assertEqual(UrlPath.fix_path('foo/bar'), 'foo/bar')

    def test_fix_path_5(self):
        # Internal slashes between segments are preserved; only the outer ones are removed.
        self.assertEqual(UrlPath.fix_path('/a/b/c/'), 'a/b/c')

import unittest

class AgentTest_add(unittest.TestCase):

    def test_add_1(self):
        # Docstring example: adding 'foo' then 'bar' gives ['foo', 'bar'].
        url_path = UrlPath()
        url_path.add('foo')
        url_path.add('bar')
        self.assertEqual(url_path.segments, ['foo', 'bar'])

    def test_add_2(self):
        # A single segment added to a fresh UrlPath becomes the only entry.
        url_path = UrlPath()
        url_path.add('foo')
        self.assertEqual(url_path.segments, ['foo'])

    def test_add_3(self):
        # Segments are appended in the order they are added.
        url_path = UrlPath()
        url_path.add('a')
        url_path.add('b')
        url_path.add('c')
        self.assertEqual(url_path.segments, ['a', 'b', 'c'])

    def test_add_4(self):
        # Each call to add increases the number of segments by exactly one.
        url_path = UrlPath()
        self.assertEqual(len(url_path.segments), 0)
        url_path.add('foo')
        self.assertEqual(len(url_path.segments), 1)
        url_path.add('bar')
        self.assertEqual(len(url_path.segments), 2)

    def test_add_5(self):
        # Each UrlPath instance keeps its own list of segments.
        first = UrlPath()
        second = UrlPath()
        first.add('foo')
        self.assertEqual(first.segments, ['foo'])
        self.assertEqual(second.segments, [])

import unittest

class AgentTest_parse(unittest.TestCase):

    def test_parse_1(self):
        # Docstring example: leading and trailing slashes are dropped and the rest split into segments.
        url_path = UrlPath()
        url_path.parse('/foo/bar/', 'utf-8')
        self.assertEqual(url_path.segments, ['foo', 'bar'])

    def test_parse_2(self):
        # Only a trailing slash is present.
        url_path = UrlPath()
        url_path.parse('foo/bar/', 'utf-8')
        self.assertEqual(url_path.segments, ['foo', 'bar'])

    def test_parse_3(self):
        # Only a leading slash is present.
        url_path = UrlPath()
        url_path.parse('/foo/bar', 'utf-8')
        self.assertEqual(url_path.segments, ['foo', 'bar'])

    def test_parse_4(self):
        # A path with no slashes yields a single segment.
        url_path = UrlPath()
        url_path.parse('foo', 'utf-8')
        self.assertEqual(url_path.segments, ['foo'])

    def test_parse_5(self):
        # Several segments are kept in their original order.
        url_path = UrlPath()
        url_path.parse('/a/b/c/', 'utf-8')
        self.assertEqual(url_path.segments, ['a', 'b', 'c'])