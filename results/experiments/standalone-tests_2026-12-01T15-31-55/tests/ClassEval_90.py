import unittest


import unittest

class AgentTest_get_scheme(unittest.TestCase):

    def test_get_scheme_1(self):
        # Example from the docstring
        urlhandler = URLHandler("https://www.baidu.com/s?wd=aaa&rsv_spt=1#page")
        self.assertEqual(urlhandler.get_scheme(), "https")

    def test_get_scheme_2(self):
        # http scheme with a host and path
        urlhandler = URLHandler("http://example.com/index.html")
        self.assertEqual(urlhandler.get_scheme(), "http")

    def test_get_scheme_3(self):
        # Scheme other than http/https is returned as-is
        urlhandler = URLHandler("ftp://files.example.org/pub/readme.txt")
        self.assertEqual(urlhandler.get_scheme(), "ftp")

    def test_get_scheme_4(self):
        # URL with no path, query or fragment still yields the scheme
        urlhandler = URLHandler("https://www.example.com")
        self.assertEqual(urlhandler.get_scheme(), "https")

    def test_get_scheme_5(self):
        # Scheme is returned as a string, without the "://" separator
        urlhandler = URLHandler("https://www.baidu.com:8080/s?wd=aaa")
        scheme = urlhandler.get_scheme()
        self.assertIsInstance(scheme, str)
        self.assertEqual(scheme, "https")
        self.assertNotIn("://", scheme)

import unittest

class AgentTest_get_host(unittest.TestCase):

    def test_get_host_1(self):
        # Example from the docstring
        urlhandler = URLHandler("https://www.baidu.com/s?wd=aaa&rsv_spt=1#page")
        self.assertEqual(urlhandler.get_host(), "www.baidu.com")

    def test_get_host_2(self):
        # http scheme with a simple host and a path
        urlhandler = URLHandler("http://example.com/index.html")
        self.assertEqual(urlhandler.get_host(), "example.com")

    def test_get_host_3(self):
        # URL with no path, query or fragment still yields the host domain name
        urlhandler = URLHandler("https://www.example.com")
        self.assertEqual(urlhandler.get_host(), "www.example.com")

    def test_get_host_4(self):
        # Host is returned without the scheme, path, query or fragment
        urlhandler = URLHandler("https://docs.example.org/guide/start?lang=en#intro")
        host = urlhandler.get_host()
        self.assertIsInstance(host, str)
        self.assertEqual(host, "docs.example.org")
        self.assertNotIn("://", host)
        self.assertNotIn("/", host)
        self.assertNotIn("?", host)
        self.assertNotIn("#", host)

    def test_get_host_5(self):
        # Host is extracted when the URL has a query but no path
        urlhandler = URLHandler("https://www.baidu.com?wd=aaa")
        self.assertEqual(urlhandler.get_host(), "www.baidu.com")

import unittest

class AgentTest_get_path(unittest.TestCase):

    def test_get_path_1(self):
        # Example from the docstring: path includes query and fragment
        urlhandler = URLHandler("https://www.baidu.com/s?wd=aaa&rsv_spt=1#page")
        self.assertEqual(urlhandler.get_path(), "/s?wd=aaa&rsv_spt=1#page")

    def test_get_path_2(self):
        # Simple path with no query or fragment
        urlhandler = URLHandler("http://example.com/index.html")
        self.assertEqual(urlhandler.get_path(), "/index.html")

    def test_get_path_3(self):
        # Path followed by a query, with no fragment
        urlhandler = URLHandler("https://www.baidu.com/s?wd=aaa")
        self.assertEqual(urlhandler.get_path(), "/s?wd=aaa")

    def test_get_path_4(self):
        # Path followed by a fragment, with no query
        urlhandler = URLHandler("https://docs.example.org/guide/start#intro")
        self.assertEqual(urlhandler.get_path(), "/guide/start#intro")

    def test_get_path_5(self):
        # Path is returned as a string and does not contain the scheme or host
        urlhandler = URLHandler("https://www.baidu.com:8080/s?wd=aaa")
        path = urlhandler.get_path()
        self.assertIsInstance(path, str)
        self.assertEqual(path, "/s?wd=aaa")
        self.assertNotIn("://", path)
        self.assertNotIn("www.baidu.com", path)
        self.assertNotIn("8080", path)

import unittest

class AgentTest_get_query_params(unittest.TestCase):

    def test_get_query_params_1(self):
        # Example from the docstring: multiple parameters, fragment excluded from values
        urlhandler = URLHandler("https://www.baidu.com/s?wd=aaa&rsv_spt=1#page")
        self.assertEqual(urlhandler.get_query_params(), {"wd": "aaa", "rsv_spt": "1"})

    def test_get_query_params_2(self):
        # Return value is a dict
        urlhandler = URLHandler("https://www.baidu.com/s?wd=aaa&rsv_spt=1#page")
        self.assertIsInstance(urlhandler.get_query_params(), dict)

    def test_get_query_params_3(self):
        # Single request parameter is returned as a one-entry dict
        urlhandler = URLHandler("https://www.example.com/search?q=hello")
        self.assertEqual(urlhandler.get_query_params(), {"q": "hello"})

    def test_get_query_params_4(self):
        # Fragment after '#' is not part of the parameter values
        urlhandler = URLHandler("http://example.com/index.html?lang=en#top")
        self.assertEqual(urlhandler.get_query_params(), {"lang": "en"})

    def test_get_query_params_5(self):
        # Port in the host does not affect the request parameters
        urlhandler = URLHandler("https://www.baidu.com:8080/s?wd=aaa")
        self.assertEqual(urlhandler.get_query_params(), {"wd": "aaa"})

import unittest

class AgentTest_get_fragment(unittest.TestCase):

    def test_get_fragment_1(self):
        # Example from the docstring
        urlhandler = URLHandler("https://www.baidu.com/s?wd=aaa&rsv_spt=1#page")
        self.assertEqual(urlhandler.get_fragment(), "page")

    def test_get_fragment_2(self):
        # Fragment after a path with no query string
        urlhandler = URLHandler("https://docs.example.org/guide/start#intro")
        self.assertEqual(urlhandler.get_fragment(), "intro")

    def test_get_fragment_3(self):
        # Fragment is returned without the '#' character
        urlhandler = URLHandler("http://example.com/index.html?lang=en#top")
        fragment = urlhandler.get_fragment()
        self.assertIsInstance(fragment, str)
        self.assertEqual(fragment, "top")
        self.assertNotIn("#", fragment)

    def test_get_fragment_4(self):
        # Port in the host does not affect the fragment
        urlhandler = URLHandler("https://www.baidu.com:8080/s?wd=aaa#results")
        self.assertEqual(urlhandler.get_fragment(), "results")

    def test_get_fragment_5(self):
        # Fragment includes everything after '#', including '/' characters
        urlhandler = URLHandler("https://docs.example.org/guide/start#intro/part")
        self.assertEqual(urlhandler.get_fragment(), "intro/part")