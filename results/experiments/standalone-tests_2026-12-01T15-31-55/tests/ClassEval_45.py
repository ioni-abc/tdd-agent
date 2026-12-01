import unittest


import unittest

import os

import tempfile

from PIL import Image

class AgentTest_load_image(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.processor = ImageProcessor()

        self.rgb_path = os.path.join(self.temp_dir.name, 'test_rgb.png')
        rgb_img = Image.new('RGB', (30, 20), color=(255, 0, 0))
        rgb_img.save(self.rgb_path)

        self.other_path = os.path.join(self.temp_dir.name, 'test_other.png')
        other_img = Image.new('RGB', (64, 48), color=(0, 0, 255))
        other_img.save(self.other_path)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_load_image_1(self):
        self.processor.load_image(self.rgb_path)
        self.assertIsNotNone(self.processor.image)
        self.assertIsInstance(self.processor.image, Image.Image)

    def test_load_image_2(self):
        self.processor.load_image(self.rgb_path)
        self.assertEqual(self.processor.image.width, 30)
        self.assertEqual(self.processor.image.height, 20)

    def test_load_image_3(self):
        self.processor.load_image(self.rgb_path)
        self.assertEqual(self.processor.image.mode, 'RGB')

    def test_load_image_4(self):
        self.processor.load_image(self.rgb_path)
        self.processor.load_image(self.other_path)
        self.assertEqual(self.processor.image.width, 64)
        self.assertEqual(self.processor.image.height, 48)

    def test_load_image_5(self):
        self.processor.load_image(self.rgb_path)
        self.assertEqual(self.processor.image.getpixel((0, 0)), (255, 0, 0))

import os

import tempfile

from PIL import Image

class AgentTest_save_image(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.processor = ImageProcessor()

        self.rgb_path = os.path.join(self.temp_dir.name, 'test_rgb.png')
        rgb_img = Image.new('RGB', (30, 20), color=(255, 0, 0))
        rgb_img.save(self.rgb_path)

        self.other_path = os.path.join(self.temp_dir.name, 'test_other.png')
        other_img = Image.new('RGB', (64, 48), color=(0, 0, 255))
        other_img.save(self.other_path)

        self.save_path = os.path.join(self.temp_dir.name, 'saved.png')

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_save_image_1(self):
        self.processor.load_image(self.rgb_path)
        self.processor.save_image(self.save_path)
        self.assertTrue(os.path.exists(self.save_path))

    def test_save_image_2(self):
        self.processor.load_image(self.rgb_path)
        self.processor.save_image(self.save_path)
        with Image.open(self.save_path) as saved:
            self.assertEqual(saved.width, 30)
            self.assertEqual(saved.height, 20)

    def test_save_image_3(self):
        self.processor.load_image(self.rgb_path)
        self.processor.save_image(self.save_path)
        with Image.open(self.save_path) as saved:
            self.assertEqual(saved.mode, 'RGB')
            self.assertEqual(saved.getpixel((0, 0)), (255, 0, 0))

    def test_save_image_4(self):
        self.processor.load_image(self.rgb_path)
        self.processor.load_image(self.other_path)
        self.processor.save_image(self.save_path)
        with Image.open(self.save_path) as saved:
            self.assertEqual(saved.width, 64)
            self.assertEqual(saved.height, 48)
            self.assertEqual(saved.getpixel((0, 0)), (0, 0, 255))

    def test_save_image_5(self):
        self.processor.save_image(self.save_path)
        self.assertFalse(os.path.exists(self.save_path))

import os

import tempfile

from PIL import Image

class AgentTest_resize_image(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.processor = ImageProcessor()

        self.rgb_path = os.path.join(self.temp_dir.name, 'test_rgb.png')
        rgb_img = Image.new('RGB', (30, 20), color=(255, 0, 0))
        rgb_img.save(self.rgb_path)

        self.other_path = os.path.join(self.temp_dir.name, 'test_other.png')
        other_img = Image.new('RGB', (64, 48), color=(0, 0, 255))
        other_img.save(self.other_path)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_resize_image_1(self):
        self.processor.load_image(self.rgb_path)
        self.processor.resize_image(300, 300)
        self.assertEqual(self.processor.image.width, 300)
        self.assertEqual(self.processor.image.height, 300)

    def test_resize_image_2(self):
        self.processor.load_image(self.rgb_path)
        self.processor.resize_image(100, 50)
        self.assertEqual(self.processor.image.width, 100)
        self.assertEqual(self.processor.image.height, 50)

    def test_resize_image_3(self):
        self.processor.load_image(self.other_path)
        self.processor.resize_image(128, 96)
        self.assertEqual(self.processor.image.width, 128)
        self.assertEqual(self.processor.image.height, 96)

    def test_resize_image_4(self):
        self.processor.load_image(self.other_path)
        self.processor.resize_image(16, 12)
        self.assertEqual(self.processor.image.width, 16)
        self.assertEqual(self.processor.image.height, 12)

    def test_resize_image_5(self):
        self.processor.load_image(self.rgb_path)
        self.processor.resize_image(200, 150)
        self.processor.resize_image(40, 30)
        self.assertEqual(self.processor.image.width, 40)
        self.assertEqual(self.processor.image.height, 30)

import os

import tempfile

from PIL import Image

class AgentTest_rotate_image(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.processor = ImageProcessor()

        self.rgb_path = os.path.join(self.temp_dir.name, 'test_rgb.png')
        rgb_img = Image.new('RGB', (30, 20), color=(255, 0, 0))
        rgb_img.save(self.rgb_path)

        self.marked_path = os.path.join(self.temp_dir.name, 'test_marked.png')
        marked_img = Image.new('RGB', (30, 20), color=(255, 0, 0))
        marked_img.putpixel((0, 0), (0, 255, 0))
        marked_img.save(self.marked_path)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_rotate_image_1(self):
        self.processor.load_image(self.rgb_path)
        self.processor.rotate_image(0)
        self.assertEqual(self.processor.image.width, 30)
        self.assertEqual(self.processor.image.height, 20)
        self.assertEqual(self.processor.image.getpixel((0, 0)), (255, 0, 0))

    def test_rotate_image_2(self):
        self.processor.load_image(self.marked_path)
        self.processor.rotate_image(180)
        self.assertEqual(self.processor.image.width, 30)
        self.assertEqual(self.processor.image.height, 20)
        self.assertEqual(self.processor.image.getpixel((29, 19)), (0, 255, 0))

    def test_rotate_image_3(self):
        self.processor.load_image(self.rgb_path)
        self.processor.rotate_image(90)
        self.assertEqual(self.processor.image.width, 20)
        self.assertEqual(self.processor.image.height, 30)

    def test_rotate_image_4(self):
        self.processor.load_image(self.rgb_path)
        self.processor.rotate_image(270.0)
        self.assertEqual(self.processor.image.width, 20)
        self.assertEqual(self.processor.image.height, 30)

    def test_rotate_image_5(self):
        self.processor.rotate_image(90)
        self.assertIsNone(self.processor.image)

import os

import tempfile

from PIL import Image

class AgentTest_adjust_brightness(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.processor = ImageProcessor()

        self.rgb_path = os.path.join(self.temp_dir.name, 'test_rgb.png')
        rgb_img = Image.new('RGB', (30, 20), color=(255, 0, 0))
        rgb_img.putpixel((29, 19), (0, 0, 255))
        rgb_img.save(self.rgb_path)

        self.other_path = os.path.join(self.temp_dir.name, 'test_other.png')
        other_img = Image.new('RGB', (64, 48), color=(0, 0, 255))
        other_img.save(self.other_path)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_adjust_brightness_1(self):
        self.processor.load_image(self.rgb_path)
        self.processor.adjust_brightness(0.0)
        self.assertEqual(self.processor.image.getpixel((0, 0)), (0, 0, 0))
        self.assertEqual(self.processor.image.getpixel((29, 19)), (0, 0, 0))
        self.assertEqual(self.processor.image.getpixel((15, 10)), (0, 0, 0))

    def test_adjust_brightness_2(self):
        self.processor.load_image(self.rgb_path)
        self.processor.adjust_brightness(1.0)
        self.assertEqual(self.processor.image.getpixel((0, 0)), (255, 0, 0))
        self.assertEqual(self.processor.image.getpixel((29, 19)), (0, 0, 255))

    def test_adjust_brightness_3(self):
        self.processor.load_image(self.rgb_path)
        self.processor.adjust_brightness(0.5)
        red, green, blue = self.processor.image.getpixel((0, 0))
        self.assertAlmostEqual(red, 127.5, delta=1)
        self.assertAlmostEqual(green, 0, delta=1)
        self.assertAlmostEqual(blue, 0, delta=1)

    def test_adjust_brightness_4(self):
        self.processor.load_image(self.other_path)
        self.processor.adjust_brightness(0.5)
        self.assertEqual(self.processor.image.width, 64)
        self.assertEqual(self.processor.image.height, 48)
        self.assertEqual(self.processor.image.mode, 'RGB')

    def test_adjust_brightness_5(self):
        self.processor.adjust_brightness(0.5)
        self.assertIsNone(self.processor.image)