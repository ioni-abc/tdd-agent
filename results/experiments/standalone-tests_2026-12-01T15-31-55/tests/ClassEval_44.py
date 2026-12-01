import unittest


import unittest

import re

import string

import gensim

from bs4 import BeautifulSoup

class AgentTest___format_line_feed(unittest.TestCase):

    def _format_line_feed(self, text):
        # __format_line_feed is a private static method, so Python name-mangles it
        # to _HtmlUtil__format_line_feed.
        return getattr(HtmlUtil, '_HtmlUtil__format_line_feed')(text)

    def test___format_line_feed_1(self):
        # Three consecutive line breaks are replaced with a single line break.
        result = self._format_line_feed("a\n\n\nb")
        self.assertEqual(result, "a\nb")

    def test___format_line_feed_2(self):
        # Two consecutive line breaks are replaced with a single line break.
        result = self._format_line_feed("Title\n\nThis is a paragraph.")
        self.assertEqual(result, "Title\nThis is a paragraph.")

    def test___format_line_feed_3(self):
        # Text without any line breaks is returned unchanged.
        text = "This is a paragraph without line breaks."
        result = self._format_line_feed(text)
        self.assertEqual(result, text)

    def test___format_line_feed_4(self):
        # An empty string has no line breaks and remains empty.
        result = self._format_line_feed("")
        self.assertEqual(result, "")

    def test___format_line_feed_5(self):
        # Mixed content: runs of line breaks collapse, single breaks are kept.
        text = "Title\n\nThis is a paragraph.\n\n\n-CODE-\nAnother paragraph.\n\n-CODE-"
        expected = "Title\nThis is a paragraph.\n-CODE-\nAnother paragraph.\n-CODE-"
        result = self._format_line_feed(text)
        self.assertEqual(result, expected)

class AgentTest_format_line_html_text(unittest.TestCase):

    def _normalized_lines(self, text):
        # Ignore surrounding whitespace and blank lines so the tests check content and order.
        return [line.strip() for line in text.splitlines() if line.strip()]

    def test_format_line_html_text_1(self):
        # Docstring example: text is kept, code blocks are replaced with -CODE- in place.
        html = (
            "<html>\n"
            " <body>\n"
            "    <h1>Title</h1>\n"
            "    <p>This is a paragraph.</p>\n"
            "    <pre>print('Hello, world!')</pre>\n"
            "    <p>Another paragraph.</p>\n"
            "    <pre><code>for i in range(5):\n"
            "    print(i)</code></pre>\n"
            "    </body>\n"
            "    </html>"
        )
        result = HtmlUtil().format_line_html_text(html)
        expected = [
            "Title",
            "This is a paragraph.",
            "-CODE-",
            "Another paragraph.",
            "-CODE-",
        ]
        self.assertEqual(self._normalized_lines(result), expected)

    def test_format_line_html_text_2(self):
        # Code content is removed from the output and replaced by the -CODE- mark.
        html = "<html><body><p>Intro text.</p><pre>print('Hello, world!')</pre></body></html>"
        result = HtmlUtil().format_line_html_text(html)
        self.assertNotIn("print('Hello, world!')", result)
        self.assertIn("-CODE-", result)
        self.assertIn("Intro text.", result)

    def test_format_line_html_text_3(self):
        # A pre element with a nested code tag is also replaced by -CODE-.
        html = "<html><body><pre><code>for i in range(5):\n    print(i)</code></pre></body></html>"
        result = HtmlUtil().format_line_html_text(html)
        self.assertEqual(self._normalized_lines(result), ["-CODE-"])
        self.assertNotIn("range(5)", result)

    def test_format_line_html_text_4(self):
        # HTML without any pre element has no -CODE- mark, and its text is kept.
        html = "<html><body><h1>Title</h1><p>This is a paragraph.</p></body></html>"
        result = HtmlUtil().format_line_html_text(html)
        self.assertNotIn("-CODE-", result)
        self.assertEqual(self._normalized_lines(result), ["Title", "This is a paragraph."])

    def test_format_line_html_text_5(self):
        # The output is plain text: HTML tags such as <h1>, <p> and <pre> are not kept.
        html = (
            "<html><body>\n"
            "<h1>Title</h1>\n"
            "<p>This is a paragraph.</p>\n"
            "<pre>print('Hello, world!')</pre>\n"
            "</body></html>"
        )
        result = HtmlUtil().format_line_html_text(html)
        for tag in ("<html", "<body", "<h1", "<p", "<pre", "</p>", "</h1>", "</pre>"):
            self.assertNotIn(tag, result)
        self.assertIn("Title", result)
        self.assertIn("This is a paragraph.", result)

class AgentTest_extract_code_from_html_text(unittest.TestCase):

    def _normalized_lines(self, text):
        # Ignore indentation and blank lines so the tests check content and order.
        return [line.strip() for line in text.splitlines() if line.strip()]

    def test_extract_code_from_html_text_1(self):
        # Docstring example: the two code blocks are returned in document order.
        html = (
            "<html>\n"
            " <body>\n"
            "    <h1>Title</h1>\n"
            "    <p>This is a paragraph.</p>\n"
            "    <pre>print('Hello, world!')</pre>\n"
            "    <p>Another paragraph.</p>\n"
            "    <pre><code>for i in range(5):\n"
            "    print(i)</code></pre>\n"
            "    </body>\n"
            "    </html>"
        )
        result = HtmlUtil().extract_code_from_html_text(html)
        self.assertIsInstance(result, list)
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0], "print('Hello, world!')")
        self.assertEqual(self._normalized_lines(result[1]), ["for i in range(5):", "print(i)"])

    def test_extract_code_from_html_text_2(self):
        # A pre element with a nested code tag yields only the code text, without tags.
        html = "<html><body><pre><code>x = 1</code></pre></body></html>"
        result = HtmlUtil().extract_code_from_html_text(html)
        self.assertEqual(result, ["x = 1"])

    def test_extract_code_from_html_text_3(self):
        # HTML without any pre element contains no code, so the result is an empty list.
        html = "<html><body><h1>Title</h1><p>This is a paragraph.</p></body></html>"
        result = HtmlUtil().extract_code_from_html_text(html)
        self.assertEqual(result, [])

    def test_extract_code_from_html_text_4(self):
        # Several code blocks are all returned, preserving their order in the document.
        html = (
            "<html><body>"
            "<pre>first_block()</pre>"
            "<p>Some text between.</p>"
            "<pre>second_block()</pre>"
            "<pre>third_block()</pre>"
            "</body></html>"
        )
        result = HtmlUtil().extract_code_from_html_text(html)
        self.assertEqual(result, ["first_block()", "second_block()", "third_block()"])

    def test_extract_code_from_html_text_5(self):
        # Ordinary paragraph and heading text is not code, so it is not returned.
        html = (
            "<html><body>"
            "<h1>Heading only text</h1>"
            "<p>Paragraph text that is not code.</p>"
            "<pre>a = 1</pre>"
            "</body></html>"
        )
        result = HtmlUtil().extract_code_from_html_text(html)
        self.assertEqual(result, ["a = 1"])
        for item in result:
            self.assertNotIn("Paragraph text", item)
            self.assertNotIn("Heading only text", item)