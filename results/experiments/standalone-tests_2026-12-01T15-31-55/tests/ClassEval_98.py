import unittest


import unittest

import os

import tempfile

import xml.etree.ElementTree as ET

class AgentTest_read_xml(unittest.TestCase):

    def _write_temp_xml(self, content, name='test.xml'):
        directory = tempfile.mkdtemp()
        self.addCleanup(lambda: self._remove_dir(directory))
        path = os.path.join(directory, name)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
        return path

    def _remove_dir(self, directory):
        for entry in os.listdir(directory):
            os.remove(os.path.join(directory, entry))
        os.rmdir(directory)

    def test_read_xml_1(self):
        path = self._write_temp_xml(
            '<root><item>apple</item><item>banana</item><item>orange</item></root>'
        )
        xml_processor = XMLProcessor(path)
        result = xml_processor.read_xml()
        self.assertIsInstance(result, ET.Element)

    def test_read_xml_2(self):
        path = self._write_temp_xml(
            '<root><item>apple</item><item>banana</item><item>orange</item></root>'
        )
        xml_processor = XMLProcessor(path)
        root_element = xml_processor.read_xml()
        self.assertEqual(root_element.tag, 'root')

    def test_read_xml_3(self):
        path = self._write_temp_xml(
            '<root><item>apple</item><item>banana</item><item>orange</item></root>'
        )
        xml_processor = XMLProcessor(path)
        root_element = xml_processor.read_xml()
        texts = [child.text for child in root_element.findall('item')]
        self.assertEqual(texts, ['apple', 'banana', 'orange'])

    def test_read_xml_4(self):
        path_a = self._write_temp_xml('<alpha><item>one</item></alpha>', name='a.xml')
        path_b = self._write_temp_xml('<beta><item>two</item></beta>', name='b.xml')
        processor_a = XMLProcessor(path_a)
        processor_b = XMLProcessor(path_b)
        root_a = processor_a.read_xml()
        root_b = processor_b.read_xml()
        self.assertEqual(root_a.tag, 'alpha')
        self.assertEqual(root_b.tag, 'beta')
        self.assertEqual(root_a.find('item').text, 'one')
        self.assertEqual(root_b.find('item').text, 'two')

    def test_read_xml_5(self):
        path = self._write_temp_xml(
            '<root><section><item>nested</item></section></root>'
        )
        xml_processor = XMLProcessor(path)
        root_element = xml_processor.read_xml()
        section = root_element.find('section')
        self.assertIsNotNone(section)
        self.assertEqual(section.find('item').text, 'nested')

import unittest

import os

import tempfile

import xml.etree.ElementTree as ET

class AgentTest_write_xml(unittest.TestCase):

    def _make_temp_dir(self):
        directory = tempfile.mkdtemp()
        self.addCleanup(lambda: self._remove_dir(directory))
        return directory

    def _remove_dir(self, directory):
        for entry in os.listdir(directory):
            path = os.path.join(directory, entry)
            if os.path.isdir(path):
                self._remove_dir(path)
            else:
                os.remove(path)
        os.rmdir(directory)

    def _write_source_xml(self, directory, content, name='source.xml'):
        path = os.path.join(directory, name)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
        return path

    def test_write_xml_1(self):
        directory = self._make_temp_dir()
        source = self._write_source_xml(
            directory,
            '<root><item>apple</item><item>banana</item><item>orange</item></root>'
        )
        output = os.path.join(directory, 'output.xml')
        xml_processor = XMLProcessor(source)
        xml_processor.read_xml()
        success = xml_processor.write_xml(output)
        self.assertIs(success, True)

    def test_write_xml_2(self):
        directory = self._make_temp_dir()
        source = self._write_source_xml(
            directory,
            '<root><item>apple</item><item>banana</item><item>orange</item></root>'
        )
        output = os.path.join(directory, 'output.xml')
        xml_processor = XMLProcessor(source)
        xml_processor.read_xml()
        xml_processor.write_xml(output)
        self.assertTrue(os.path.exists(output))

    def test_write_xml_3(self):
        directory = self._make_temp_dir()
        source = self._write_source_xml(
            directory,
            '<root><item>apple</item><item>banana</item><item>orange</item></root>'
        )
        output = os.path.join(directory, 'output.xml')
        xml_processor = XMLProcessor(source)
        xml_processor.read_xml()
        xml_processor.write_xml(output)
        written_root = ET.parse(output).getroot()
        self.assertEqual(written_root.tag, 'root')

    def test_write_xml_4(self):
        directory = self._make_temp_dir()
        source = self._write_source_xml(
            directory,
            '<root><item>apple</item><item>banana</item><item>orange</item></root>'
        )
        output = os.path.join(directory, 'output.xml')
        xml_processor = XMLProcessor(source)
        xml_processor.read_xml()
        xml_processor.write_xml(output)
        written_root = ET.parse(output).getroot()
        texts = [child.text for child in written_root.findall('item')]
        self.assertEqual(texts, ['apple', 'banana', 'orange'])

    def test_write_xml_5(self):
        directory = self._make_temp_dir()
        source = self._write_source_xml(
            directory,
            '<root><item>apple</item><item>banana</item><item>orange</item></root>'
        )
        missing_dir = os.path.join(directory, 'does_not_exist')
        output = os.path.join(missing_dir, 'output.xml')
        xml_processor = XMLProcessor(source)
        xml_processor.read_xml()
        success = xml_processor.write_xml(output)
        self.assertIs(success, False)

import unittest

import os

import tempfile

import xml.etree.ElementTree as ET

class AgentTest_process_xml_data(unittest.TestCase):

    def _make_temp_dir(self):
        directory = tempfile.mkdtemp()
        self.addCleanup(lambda: self._remove_dir(directory))
        return directory

    def _remove_dir(self, directory):
        for entry in os.listdir(directory):
            path = os.path.join(directory, entry)
            if os.path.isdir(path):
                self._remove_dir(path)
            else:
                os.remove(path)
        os.rmdir(directory)

    def _write_source_xml(self, directory, content, name='source.xml'):
        path = os.path.join(directory, name)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
        return path

    def test_process_xml_data_1(self):
        directory = self._make_temp_dir()
        source = self._write_source_xml(
            directory,
            '<root><item>apple</item><item>banana</item><item>orange</item></root>'
        )
        output = os.path.join(directory, 'processed.xml')
        xml_processor = XMLProcessor(source)
        xml_processor.read_xml()
        success = xml_processor.process_xml_data(output)
        self.assertIs(success, True)

    def test_process_xml_data_2(self):
        directory = self._make_temp_dir()
        source = self._write_source_xml(
            directory,
            '<root><item>apple</item><item>banana</item><item>orange</item></root>'
        )
        output = os.path.join(directory, 'processed.xml')
        xml_processor = XMLProcessor(source)
        xml_processor.read_xml()
        xml_processor.process_xml_data(output)
        self.assertTrue(os.path.exists(output))

    def test_process_xml_data_3(self):
        directory = self._make_temp_dir()
        source = self._write_source_xml(
            directory,
            '<root><item>apple</item><item>banana</item><item>orange</item></root>'
        )
        output = os.path.join(directory, 'processed.xml')
        xml_processor = XMLProcessor(source)
        xml_processor.read_xml()
        xml_processor.process_xml_data(output)
        written_root = ET.parse(output).getroot()
        self.assertIsInstance(written_root, ET.Element)

    def test_process_xml_data_4(self):
        directory = self._make_temp_dir()
        source = self._write_source_xml(
            directory,
            '<root><item>apple</item><item>banana</item><item>orange</item></root>'
        )
        output = os.path.join(directory, 'processed.xml')
        with open(source, 'rb') as f:
            original_bytes = f.read()
        xml_processor = XMLProcessor(source)
        xml_processor.read_xml()
        xml_processor.process_xml_data(output)
        with open(source, 'rb') as f:
            after_bytes = f.read()
        self.assertEqual(after_bytes, original_bytes)

    def test_process_xml_data_5(self):
        directory = self._make_temp_dir()
        source = self._write_source_xml(
            directory,
            '<root><item>apple</item><item>banana</item><item>orange</item></root>'
        )
        missing_dir = os.path.join(directory, 'does_not_exist')
        output = os.path.join(missing_dir, 'processed.xml')
        xml_processor = XMLProcessor(source)
        xml_processor.read_xml()
        success = xml_processor.process_xml_data(output)
        self.assertIs(success, False)

import unittest

import os

import tempfile

import xml.etree.ElementTree as ET

class AgentTest_find_element(unittest.TestCase):

    def _write_temp_xml(self, content, name='test.xml'):
        directory = tempfile.mkdtemp()
        self.addCleanup(lambda: self._remove_dir(directory))
        path = os.path.join(directory, name)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
        return path

    def _remove_dir(self, directory):
        for entry in os.listdir(directory):
            path = os.path.join(directory, entry)
            if os.path.isdir(path):
                self._remove_dir(path)
            else:
                os.remove(path)
        os.rmdir(directory)

    def test_find_element_1(self):
        path = self._write_temp_xml(
            '<root><item>apple</item><item>banana</item><item>orange</item></root>'
        )
        xml_processor = XMLProcessor(path)
        xml_processor.read_xml()
        items = xml_processor.find_element('item')
        self.assertIsInstance(items, list)

    def test_find_element_2(self):
        path = self._write_temp_xml(
            '<root><item>apple</item><item>banana</item><item>orange</item></root>'
        )
        xml_processor = XMLProcessor(path)
        xml_processor.read_xml()
        items = xml_processor.find_element('item')
        self.assertEqual(len(items), 3)

    def test_find_element_3(self):
        path = self._write_temp_xml(
            '<root><item>apple</item><item>banana</item><item>orange</item></root>'
        )
        xml_processor = XMLProcessor(path)
        xml_processor.read_xml()
        items = xml_processor.find_element('item')
        texts = [item.text for item in items]
        self.assertEqual(texts, ['apple', 'banana', 'orange'])

    def test_find_element_4(self):
        path = self._write_temp_xml(
            '<root><item>apple</item><item>banana</item><item>orange</item></root>'
        )
        xml_processor = XMLProcessor(path)
        xml_processor.read_xml()
        items = xml_processor.find_element('item')
        self.assertTrue(items)
        for item in items:
            self.assertIsInstance(item, ET.Element)

    def test_find_element_5(self):
        path = self._write_temp_xml(
            '<root><fruit>kiwi</fruit><item>apple</item><item>banana</item></root>'
        )
        xml_processor = XMLProcessor(path)
        xml_processor.read_xml()
        fruits = xml_processor.find_element('fruit')
        self.assertEqual(len(fruits), 1)
        self.assertEqual(fruits[0].tag, 'fruit')
        self.assertEqual(fruits[0].text, 'kiwi')