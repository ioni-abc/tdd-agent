import unittest


import os

import shutil

import tempfile

import unittest

import zipfile

class AgentTest_read_zip_file(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.zip_path = os.path.join(self.temp_dir, "aaa.zip")
        with zipfile.ZipFile(self.zip_path, "w") as zf:
            zf.writestr("bbb.txt", "hello bbb")
            zf.writestr("ccc.txt", "hello ccc")
        with open(self.zip_path, "rb") as f:
            self.zip_bytes = f.read()
        self.opened_files = []

    def tearDown(self):
        for f in self.opened_files:
            try:
                f.close()
            except Exception:
                pass
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def _track(self, result):
        if result is not None:
            self.opened_files.append(result)
        return result

    def test_read_zip_file_1(self):
        # An existing zip file should yield an open file object (not None).
        zfp = ZipFileProcessor(self.zip_path)
        file = self._track(zfp.read_zip_file())
        self.assertIsNotNone(file)

    def test_read_zip_file_2(self):
        # The returned object should be an open file object, not a closed one.
        zfp = ZipFileProcessor(self.zip_path)
        file = self._track(zfp.read_zip_file())
        self.assertIsNotNone(file)
        self.assertFalse(file.closed)

    def test_read_zip_file_3(self):
        # The returned file object should provide the contents of the zip file.
        zfp = ZipFileProcessor(self.zip_path)
        file = self._track(zfp.read_zip_file())
        self.assertIsNotNone(file)
        self.assertEqual(file.read(), self.zip_bytes)

    def test_read_zip_file_4(self):
        # The returned file object should be usable as a zip archive,
        # exposing the members that were compressed into it.
        zfp = ZipFileProcessor(self.zip_path)
        file = self._track(zfp.read_zip_file())
        self.assertIsNotNone(file)
        file.seek(0)
        with zipfile.ZipFile(file) as zf:
            self.assertEqual(sorted(zf.namelist()), ["bbb.txt", "ccc.txt"])

    def test_read_zip_file_5(self):
        # If the file does not exist, the method should return None.
        missing_path = os.path.join(self.temp_dir, "does_not_exist.zip")
        zfp = ZipFileProcessor(missing_path)
        result = self._track(zfp.read_zip_file())
        self.assertIsNone(result)

import os

import shutil

import tempfile

import unittest

import zipfile

class AgentTest_extract_all(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.zip_path = os.path.join(self.temp_dir, "aaa.zip")
        with zipfile.ZipFile(self.zip_path, "w") as zf:
            zf.writestr("bbb.txt", "hello bbb")
            zf.writestr("ccc.txt", "hello ccc")
        self.output_dir = os.path.join(self.temp_dir, "output")

    def tearDown(self):
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_extract_all_1(self):
        # Extracting an existing zip file should report success with True.
        zfp = ZipFileProcessor(self.zip_path)
        result = zfp.extract_all(self.output_dir)
        self.assertIs(result, True)

    def test_extract_all_2(self):
        # After a successful extraction, every member should exist in the output path.
        zfp = ZipFileProcessor(self.zip_path)
        zfp.extract_all(self.output_dir)
        self.assertTrue(os.path.isfile(os.path.join(self.output_dir, "bbb.txt")))
        self.assertTrue(os.path.isfile(os.path.join(self.output_dir, "ccc.txt")))

    def test_extract_all_3(self):
        # The extracted files should contain the same content as the originals.
        zfp = ZipFileProcessor(self.zip_path)
        zfp.extract_all(self.output_dir)
        with open(os.path.join(self.output_dir, "bbb.txt"), "rb") as f:
            self.assertEqual(f.read(), b"hello bbb")
        with open(os.path.join(self.output_dir, "ccc.txt"), "rb") as f:
            self.assertEqual(f.read(), b"hello ccc")

    def test_extract_all_4(self):
        # The output path may be nested and not yet exist; extraction should still succeed.
        nested_output = os.path.join(self.temp_dir, "result", "aaa")
        zfp = ZipFileProcessor(self.zip_path)
        result = zfp.extract_all(nested_output)
        self.assertIs(result, True)
        self.assertTrue(os.path.isfile(os.path.join(nested_output, "bbb.txt")))
        self.assertTrue(os.path.isfile(os.path.join(nested_output, "ccc.txt")))

    def test_extract_all_5(self):
        # If the zip file does not exist, the extraction should report failure with False.
        missing_path = os.path.join(self.temp_dir, "does_not_exist.zip")
        zfp = ZipFileProcessor(missing_path)
        result = zfp.extract_all(self.output_dir)
        self.assertIs(result, False)

import unittest

import os

import shutil

import tempfile

import zipfile

class AgentTest_extract_file(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.zip_path = os.path.join(self.temp_dir, "aaa.zip")
        with zipfile.ZipFile(self.zip_path, "w") as zf:
            zf.writestr("bbb.txt", "hello bbb")
            zf.writestr("ccc.txt", "hello ccc")
        self.output_dir = os.path.join(self.temp_dir, "output")

    def tearDown(self):
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_extract_file_1(self):
        # Extracting an existing member from the zip file should report success with True.
        zfp = ZipFileProcessor(self.zip_path)
        result = zfp.extract_file("bbb.txt", self.output_dir)
        self.assertIs(result, True)

    def test_extract_file_2(self):
        # The named file should be placed in the specified output path.
        zfp = ZipFileProcessor(self.zip_path)
        zfp.extract_file("bbb.txt", self.output_dir)
        self.assertTrue(os.path.isfile(os.path.join(self.output_dir, "bbb.txt")))

    def test_extract_file_3(self):
        # The extracted file should contain the same content as the original member.
        zfp = ZipFileProcessor(self.zip_path)
        zfp.extract_file("bbb.txt", self.output_dir)
        with open(os.path.join(self.output_dir, "bbb.txt"), "rb") as f:
            self.assertEqual(f.read(), b"hello bbb")

    def test_extract_file_4(self):
        # Only the specified file should be extracted; other members must not be extracted.
        zfp = ZipFileProcessor(self.zip_path)
        zfp.extract_file("bbb.txt", self.output_dir)
        self.assertFalse(os.path.exists(os.path.join(self.output_dir, "ccc.txt")))

    def test_extract_file_5(self):
        # If the named file is not in the zip file, the extraction should report failure with False.
        zfp = ZipFileProcessor(self.zip_path)
        result = zfp.extract_file("does_not_exist.txt", self.output_dir)
        self.assertIs(result, False)

import os

import shutil

import tempfile

import unittest

import zipfile

class AgentTest_create_zip_file(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.original_cwd = os.getcwd()
        os.chdir(self.temp_dir)
        with open("bbb.txt", "w") as f:
            f.write("hello bbb")
        with open("ccc.txt", "w") as f:
            f.write("hello ccc")
        with open("ddd.txt", "w") as f:
            f.write("hello ddd")
        self.output_path = os.path.join(self.temp_dir, "bcd.zip")

    def tearDown(self):
        os.chdir(self.original_cwd)
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_create_zip_file_1(self):
        # Compressing existing files should report success with True.
        zfp = ZipFileProcessor("aaa.zip")
        result = zfp.create_zip_file(["bbb.txt", "ccc.txt"], self.output_path)
        self.assertIs(result, True)

    def test_create_zip_file_2(self):
        # After a successful compression, a zip file should exist at the specified output path.
        zfp = ZipFileProcessor("aaa.zip")
        zfp.create_zip_file(["bbb.txt", "ccc.txt"], self.output_path)
        self.assertTrue(os.path.isfile(self.output_path))
        self.assertTrue(zipfile.is_zipfile(self.output_path))

    def test_create_zip_file_3(self):
        # The created zip file should contain exactly the files listed for compression.
        zfp = ZipFileProcessor("aaa.zip")
        zfp.create_zip_file(["bbb.txt", "ccc.txt", "ddd.txt"], self.output_path)
        with zipfile.ZipFile(self.output_path) as zf:
            self.assertEqual(sorted(zf.namelist()), ["bbb.txt", "ccc.txt", "ddd.txt"])

    def test_create_zip_file_4(self):
        # The compressed members should hold the same content as the original files.
        zfp = ZipFileProcessor("aaa.zip")
        zfp.create_zip_file(["bbb.txt", "ccc.txt"], self.output_path)
        with zipfile.ZipFile(self.output_path) as zf:
            self.assertEqual(zf.read("bbb.txt"), b"hello bbb")
            self.assertEqual(zf.read("ccc.txt"), b"hello ccc")

    def test_create_zip_file_5(self):
        # If a listed file does not exist, the compression should report failure with False.
        zfp = ZipFileProcessor("aaa.zip")
        result = zfp.create_zip_file(["bbb.txt", "does_not_exist.txt"], self.output_path)
        self.assertIs(result, False)