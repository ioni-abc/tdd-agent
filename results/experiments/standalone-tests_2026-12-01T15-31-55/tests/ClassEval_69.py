import unittest


import os

import shutil

import tempfile

import unittest

import PyPDF2

class AgentTest_merge_pdfs(unittest.TestCase):

    def setUp(self):
        self.tmp_dir = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.tmp_dir, ignore_errors=True)

    def _make_pdf(self, name, num_pages):
        path = os.path.join(self.tmp_dir, name)
        writer = PyPDF2.PdfFileWriter()
        for _ in range(num_pages):
            writer.addBlankPage(612, 792)
        with open(path, "wb") as f:
            writer.write(f)
        return path

    def _count_pages(self, path):
        with open(path, "rb") as f:
            return PyPDF2.PdfFileReader(f).numPages

    def test_merge_pdfs_1(self):
        a = self._make_pdf("a.pdf", 2)
        b = self._make_pdf("b.pdf", 3)
        out = os.path.join(self.tmp_dir, "out.pdf")
        handler = PDFHandler([a, b])
        result = handler.merge_pdfs(out)
        self.assertEqual(result, f"Merged PDFs saved at {out}")

    def test_merge_pdfs_2(self):
        a = self._make_pdf("a.pdf", 2)
        b = self._make_pdf("b.pdf", 3)
        out = os.path.join(self.tmp_dir, "out.pdf")
        handler = PDFHandler([a, b])
        handler.merge_pdfs(out)
        self.assertTrue(os.path.exists(out))

    def test_merge_pdfs_3(self):
        a = self._make_pdf("a.pdf", 2)
        b = self._make_pdf("b.pdf", 3)
        out = os.path.join(self.tmp_dir, "out.pdf")
        handler = PDFHandler([a, b])
        handler.merge_pdfs(out)
        self.assertEqual(self._count_pages(out), 5)

    def test_merge_pdfs_4(self):
        a = self._make_pdf("a.pdf", 1)
        b = self._make_pdf("b.pdf", 1)
        c = self._make_pdf("c.pdf", 4)
        out = os.path.join(self.tmp_dir, "merged_result.pdf")
        handler = PDFHandler([a, b, c])
        result = handler.merge_pdfs(out)
        self.assertEqual(result, f"Merged PDFs saved at {out}")
        self.assertEqual(self._count_pages(out), 6)

    def test_merge_pdfs_5(self):
        a = self._make_pdf("single.pdf", 4)
        out = os.path.join(self.tmp_dir, "single_out.pdf")
        handler = PDFHandler([a])
        result = handler.merge_pdfs(out)
        self.assertEqual(result, f"Merged PDFs saved at {out}")
        self.assertTrue(os.path.exists(out))
        self.assertEqual(self._count_pages(out), 4)

import unittest

import os

import shutil

import tempfile

import unittest

import PyPDF2

class AgentTest_extract_text_from_pdfs(unittest.TestCase):

    def setUp(self):
        self.tmp_dir = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.tmp_dir, ignore_errors=True)

    def _make_text_pdf(self, name, text):
        """Build a minimal one-page PDF whose only content is the given text."""
        path = os.path.join(self.tmp_dir, name)
        content = f"BT /F1 24 Tf 72 720 Td ({text}) Tj ET".encode("latin-1")
        objects = [
            b"<< /Type /Catalog /Pages 2 0 R >>",
            b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
            b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] "
            b"/Contents 4 0 R /Resources << /Font << /F1 5 0 R >> >> >>",
            b"<< /Length " + str(len(content)).encode() + b" >>\nstream\n"
            + content + b"\nendstream",
            b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
        ]
        out = bytearray(b"%PDF-1.4\n")
        offsets = []
        for i, obj in enumerate(objects, start=1):
            offsets.append(len(out))
            out += f"{i} 0 obj\n".encode() + obj + b"\nendobj\n"
        xref_pos = len(out)
        out += f"xref\n0 {len(objects) + 1}\n".encode()
        out += b"0000000000 65535 f \n"
        for off in offsets:
            out += f"{off:010d} 00000 n \n".encode()
        out += (
            f"trailer\n<< /Size {len(objects) + 1} /Root 1 0 R >>\n"
            f"startxref\n{xref_pos}\n%%EOF\n"
        ).encode()
        with open(path, "wb") as f:
            f.write(bytes(out))
        return path

    def _normalise(self, texts):
        return [t.strip() for t in texts]

    def test_extract_text_from_pdfs_1(self):
        a = self._make_text_pdf("a.pdf", "Test a.pdf")
        handler = PDFHandler([a])
        result = handler.extract_text_from_pdfs()
        self.assertIsInstance(result, list)
        self.assertEqual(len(result), 1)
        self.assertEqual(self._normalise(result), ["Test a.pdf"])

    def test_extract_text_from_pdfs_2(self):
        a = self._make_text_pdf("a.pdf", "Test a.pdf")
        b = self._make_text_pdf("b.pdf", "Test b.pdf")
        handler = PDFHandler([a, b])
        result = handler.extract_text_from_pdfs()
        self.assertEqual(self._normalise(result), ["Test a.pdf", "Test b.pdf"])

    def test_extract_text_from_pdfs_3(self):
        a = self._make_text_pdf("a.pdf", "Test a.pdf")
        b = self._make_text_pdf("b.pdf", "Test b.pdf")
        handler = PDFHandler([b, a])
        result = handler.extract_text_from_pdfs()
        self.assertEqual(self._normalise(result), ["Test b.pdf", "Test a.pdf"])

    def test_extract_text_from_pdfs_4(self):
        a = self._make_text_pdf("a.pdf", "Test a.pdf")
        b = self._make_text_pdf("b.pdf", "Test b.pdf")
        handler = PDFHandler([a, b])
        result = handler.extract_text_from_pdfs()
        self.assertIsInstance(result, list)
        for item in result:
            self.assertIsInstance(item, str)

    def test_extract_text_from_pdfs_5(self):
        a = self._make_text_pdf("a.pdf", "Test a.pdf")
        b = self._make_text_pdf("b.pdf", "Test b.pdf")
        c = self._make_text_pdf("c.pdf", "Test c.pdf")
        handler = PDFHandler([a, b, c])
        result = handler.extract_text_from_pdfs()
        self.assertEqual(len(result), 3)
        self.assertEqual(
            self._normalise(result),
            ["Test a.pdf", "Test b.pdf", "Test c.pdf"],
        )