import unittest


import os

import tempfile

import unittest

from docx import Document

class AgentTest_read_text(unittest.TestCase):

    def setUp(self):
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp_dir.cleanup)

    def _make_docx(self, name, paragraphs):
        path = os.path.join(self.tmp_dir.name, name)
        document = Document()
        for text in paragraphs:
            document.add_paragraph(text)
        document.save(path)
        return path

    def test_read_text_1(self):
        path = self._make_docx("single.docx", ["Hello world"])
        handler = DocFileHandler(path)
        result = handler.read_text()
        self.assertIsInstance(result, str)
        self.assertIn("Hello world", result)

    def test_read_text_2(self):
        path = self._make_docx("multi.docx", ["First paragraph", "Second paragraph"])
        handler = DocFileHandler(path)
        result = handler.read_text()
        self.assertIsInstance(result, str)
        self.assertIn("First paragraph", result)
        self.assertIn("Second paragraph", result)
        self.assertLess(result.index("First paragraph"), result.index("Second paragraph"))

    def test_read_text_3(self):
        path = self._make_docx("empty.docx", [])
        handler = DocFileHandler(path)
        result = handler.read_text()
        self.assertIsInstance(result, str)
        self.assertEqual(result.strip(), "")

    def test_read_text_4(self):
        text = "Café naïve — 日本語 €100"
        path = self._make_docx("unicode.docx", [text])
        handler = DocFileHandler(path)
        result = handler.read_text()
        self.assertIsInstance(result, str)
        self.assertIn(text, result)

    def test_read_text_5(self):
        path = self._make_docx("repeat.docx", ["Stable content"])
        handler = DocFileHandler(path)
        first = handler.read_text()
        second = handler.read_text()
        self.assertIsInstance(first, str)
        self.assertEqual(first, second)
        self.assertIn("Stable content", first)

import os

import tempfile

import unittest

from docx import Document

class AgentTest_add_heading(unittest.TestCase):

    def setUp(self):
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp_dir.cleanup)

    def _make_docx(self, name, paragraphs):
        path = os.path.join(self.tmp_dir.name, name)
        document = Document()
        for text in paragraphs:
            document.add_paragraph(text)
        document.save(path)
        return path

    def _read_paragraphs(self, path):
        document = Document(path)
        return [(p.text, p.style.name) for p in document.paragraphs]

    def test_add_heading_1(self):
        path = self._make_docx("default_level.docx", [])
        handler = DocFileHandler(path)
        result = handler.add_heading("Introduction")
        self.assertIs(result, True)
        paragraphs = self._read_paragraphs(path)
        self.assertIn(("Introduction", "Heading 1"), paragraphs)

    def test_add_heading_2(self):
        path = self._make_docx("level_two.docx", [])
        handler = DocFileHandler(path)
        result = handler.add_heading("Background", level=2)
        self.assertIs(result, True)
        paragraphs = self._read_paragraphs(path)
        self.assertIn(("Background", "Heading 2"), paragraphs)

    def test_add_heading_3(self):
        path = self._make_docx("existing_content.docx", ["Existing body text"])
        handler = DocFileHandler(path)
        result = handler.add_heading("Details", level=3)
        self.assertIs(result, True)
        paragraphs = self._read_paragraphs(path)
        texts = [text for text, _ in paragraphs]
        self.assertIn("Existing body text", texts)
        self.assertIn("Details", texts)
        self.assertLess(texts.index("Existing body text"), texts.index("Details"))
        self.assertIn(("Details", "Heading 3"), paragraphs)

    def test_add_heading_4(self):
        path = os.path.join(self.tmp_dir.name, "missing_dir", "heading.docx")
        handler = DocFileHandler(path)
        result = handler.add_heading("Unreachable")
        self.assertIs(result, False)

    def test_add_heading_5(self):
        path = self._make_docx("multiple_levels.docx", ["Body"])
        handler = DocFileHandler(path)
        self.assertIs(handler.add_heading("Chapter", level=1), True)
        self.assertIs(handler.add_heading("Section", level=2), True)
        self.assertIs(handler.add_heading("Subsection", level=3), True)
        paragraphs = self._read_paragraphs(path)
        texts = [text for text, _ in paragraphs]
        self.assertIn("Chapter", texts)
        self.assertIn("Section", texts)
        self.assertIn("Subsection", texts)
        self.assertLess(texts.index("Chapter"), texts.index("Section"))
        self.assertLess(texts.index("Section"), texts.index("Subsection"))
        self.assertIn(("Chapter", "Heading 1"), paragraphs)
        self.assertIn(("Section", "Heading 2"), paragraphs)
        self.assertIn(("Subsection", "Heading 3"), paragraphs)

import os

import tempfile

import unittest

from docx import Document

class AgentTest_add_table(unittest.TestCase):

    def setUp(self):
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp_dir.cleanup)

    def _make_docx(self, name, paragraphs):
        path = os.path.join(self.tmp_dir.name, name)
        document = Document()
        for text in paragraphs:
            document.add_paragraph(text)
        document.save(path)
        return path

    def _cell_grid(self, table):
        return [[cell.text for cell in row.cells] for row in table.rows]

    def test_add_table_1(self):
        path = self._make_docx("basic_table.docx", [])
        handler = DocFileHandler(path)
        data = [["Name", "Age"], ["Alice", "30"]]
        result = handler.add_table(data)
        self.assertIs(result, True)
        document = Document(path)
        self.assertEqual(len(document.tables), 1)
        self.assertEqual(self._cell_grid(document.tables[0]), data)

    def test_add_table_2(self):
        path = self._make_docx("three_by_three.docx", [])
        handler = DocFileHandler(path)
        data = [
            ["A1", "B1", "C1"],
            ["A2", "B2", "C2"],
            ["A3", "B3", "C3"],
        ]
        result = handler.add_table(data)
        self.assertIs(result, True)
        document = Document(path)
        self.assertEqual(len(document.tables), 1)
        table = document.tables[0]
        self.assertEqual(len(table.rows), 3)
        self.assertEqual(len(table.columns), 3)
        self.assertEqual(self._cell_grid(table), data)

    def test_add_table_3(self):
        path = self._make_docx("existing_content.docx", ["Existing body text"])
        handler = DocFileHandler(path)
        data = [["Item", "Count"], ["Apples", "4"]]
        result = handler.add_table(data)
        self.assertIs(result, True)
        document = Document(path)
        paragraph_texts = [p.text for p in document.paragraphs]
        self.assertIn("Existing body text", paragraph_texts)
        self.assertEqual(len(document.tables), 1)
        self.assertEqual(self._cell_grid(document.tables[0]), data)

    def test_add_table_4(self):
        path = os.path.join(self.tmp_dir.name, "missing_dir", "table.docx")
        handler = DocFileHandler(path)
        result = handler.add_table([["X", "Y"], ["1", "2"]])
        self.assertIs(result, False)

    def test_add_table_5(self):
        path = self._make_docx("two_tables.docx", [])
        handler = DocFileHandler(path)
        first_data = [["First", "Table"]]
        second_data = [["Second", "Table"], ["More", "Rows"]]
        self.assertIs(handler.add_table(first_data), True)
        self.assertIs(handler.add_table(second_data), True)
        document = Document(path)
        self.assertEqual(len(document.tables), 2)
        self.assertEqual(self._cell_grid(document.tables[0]), first_data)
        self.assertEqual(self._cell_grid(document.tables[1]), second_data)

from docx.enum.text import WD_PARAGRAPH_ALIGNMENT

class AgentTest__get_alignment_value(unittest.TestCase):

    def setUp(self):
        self.handler = DocFileHandler("unused.docx")

    def test__get_alignment_value_1(self):
        result = self.handler._get_alignment_value('left')
        self.assertIsInstance(result, int)
        self.assertEqual(result, WD_PARAGRAPH_ALIGNMENT.LEFT.value)

    def test__get_alignment_value_2(self):
        result = self.handler._get_alignment_value('center')
        self.assertIsInstance(result, int)
        self.assertEqual(result, WD_PARAGRAPH_ALIGNMENT.CENTER.value)

    def test__get_alignment_value_3(self):
        result = self.handler._get_alignment_value('right')
        self.assertIsInstance(result, int)
        self.assertEqual(result, WD_PARAGRAPH_ALIGNMENT.RIGHT.value)

    def test__get_alignment_value_4(self):
        left = self.handler._get_alignment_value('left')
        center = self.handler._get_alignment_value('center')
        right = self.handler._get_alignment_value('right')
        self.assertEqual(len({left, center, right}), 3)

    def test__get_alignment_value_5(self):
        first = self.handler._get_alignment_value('center')
        second = self.handler._get_alignment_value('center')
        self.assertIsInstance(first, int)
        self.assertEqual(first, second)

import os

import tempfile

import unittest

from docx import Document

from docx.shared import Pt

from docx.enum.text import WD_PARAGRAPH_ALIGNMENT

class AgentTest_write_text(unittest.TestCase):

    def setUp(self):
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp_dir.cleanup)

    def _make_docx(self, name, paragraphs):
        path = os.path.join(self.tmp_dir.name, name)
        document = Document()
        for text in paragraphs:
            document.add_paragraph(text)
        document.save(path)
        return path

    def _find_paragraph(self, path, text):
        document = Document(path)
        for paragraph in document.paragraphs:
            if text in paragraph.text:
                return paragraph
        return None

    def test_write_text_1(self):
        path = self._make_docx("basic_write.docx", [])
        handler = DocFileHandler(path)
        result = handler.write_text("Hello from write_text")
        self.assertIs(result, True)
        document = Document(path)
        texts = [p.text for p in document.paragraphs]
        self.assertIn("Hello from write_text", "\n".join(texts))

    def test_write_text_2(self):
        path = self._make_docx("defaults.docx", [])
        handler = DocFileHandler(path)
        content = "Default formatting text"
        result = handler.write_text(content)
        self.assertIs(result, True)
        paragraph = self._find_paragraph(path, content)
        self.assertIsNotNone(paragraph)
        self.assertGreater(len(paragraph.runs), 0)
        for run in paragraph.runs:
            if run.text.strip():
                self.assertEqual(run.font.size, Pt(12))
        self.assertEqual(paragraph.alignment, WD_PARAGRAPH_ALIGNMENT.LEFT)

    def test_write_text_3(self):
        path = self._make_docx("custom_font_center.docx", [])
        handler = DocFileHandler(path)
        content = "Centered large text"
        result = handler.write_text(content, font_size=18, alignment='center')
        self.assertIs(result, True)
        paragraph = self._find_paragraph(path, content)
        self.assertIsNotNone(paragraph)
        self.assertGreater(len(paragraph.runs), 0)
        for run in paragraph.runs:
            if run.text.strip():
                self.assertEqual(run.font.size, Pt(18))
        self.assertEqual(paragraph.alignment, WD_PARAGRAPH_ALIGNMENT.CENTER)

    def test_write_text_4(self):
        path = self._make_docx("right_aligned.docx", [])
        handler = DocFileHandler(path)
        content = "Right aligned content"
        result = handler.write_text(content, alignment='right')
        self.assertIs(result, True)
        paragraph = self._find_paragraph(path, content)
        self.assertIsNotNone(paragraph)
        self.assertEqual(paragraph.alignment, WD_PARAGRAPH_ALIGNMENT.RIGHT)

    def test_write_text_5(self):
        path = os.path.join(self.tmp_dir.name, "missing_dir", "write.docx")
        handler = DocFileHandler(path)
        result = handler.write_text("Unreachable content")
        self.assertIs(result, False)