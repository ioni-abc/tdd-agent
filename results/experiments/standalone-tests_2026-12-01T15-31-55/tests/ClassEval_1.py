import unittest


import math

import unittest

class AgentTest_calculate_circle_area(unittest.TestCase):

    def test_calculate_circle_area_1(self):
        # Docstring example: radius 2 gives 12.566370614359172
        areaCalculator = AreaCalculator(2)
        self.assertAlmostEqual(areaCalculator.calculate_circle_area(), 12.566370614359172)

    def test_calculate_circle_area_2(self):
        # Unit radius: area of circle is pi * r^2 = pi
        areaCalculator = AreaCalculator(1)
        self.assertAlmostEqual(areaCalculator.calculate_circle_area(), math.pi)

    def test_calculate_circle_area_3(self):
        # Radius 3: area is 9 * pi
        areaCalculator = AreaCalculator(3)
        self.assertAlmostEqual(areaCalculator.calculate_circle_area(), 9 * math.pi)

    def test_calculate_circle_area_4(self):
        # Fractional radius 0.5: area is pi / 4
        areaCalculator = AreaCalculator(0.5)
        self.assertAlmostEqual(areaCalculator.calculate_circle_area(), math.pi / 4)

    def test_calculate_circle_area_5(self):
        # Specification says the return value is a float
        areaCalculator = AreaCalculator(2)
        self.assertIsInstance(areaCalculator.calculate_circle_area(), float)

import unittest

import math

import unittest

class AgentTest_calculate_sphere_area(unittest.TestCase):

    def test_calculate_sphere_area_1(self):
        # Docstring example: radius 2 gives 50.26548245743669 (16 * pi)
        areaCalculator = AreaCalculator(2)
        self.assertAlmostEqual(areaCalculator.calculate_sphere_area(), 50.26548245743669)

    def test_calculate_sphere_area_2(self):
        # Unit radius: surface area of sphere is 4 * pi * r^2 = 4 * pi
        areaCalculator = AreaCalculator(1)
        self.assertAlmostEqual(areaCalculator.calculate_sphere_area(), 4 * math.pi)

    def test_calculate_sphere_area_3(self):
        # Radius 3: surface area is 4 * pi * 9 = 36 * pi
        areaCalculator = AreaCalculator(3)
        self.assertAlmostEqual(areaCalculator.calculate_sphere_area(), 36 * math.pi)

    def test_calculate_sphere_area_4(self):
        # Fractional radius 0.5: surface area is 4 * pi * 0.25 = pi
        areaCalculator = AreaCalculator(0.5)
        self.assertAlmostEqual(areaCalculator.calculate_sphere_area(), math.pi)

    def test_calculate_sphere_area_5(self):
        # Specification says the return value is a float
        areaCalculator = AreaCalculator(2)
        self.assertIsInstance(areaCalculator.calculate_sphere_area(), float)

import math

class AgentTest_calculate_cylinder_area(unittest.TestCase):

    def test_calculate_cylinder_area_1(self):
        # Docstring example: radius 2, height 3 gives 62.83185307179586 (20 * pi)
        areaCalculator = AreaCalculator(2)
        self.assertAlmostEqual(areaCalculator.calculate_cylinder_area(3), 62.83185307179586)

    def test_calculate_cylinder_area_2(self):
        # Unit radius and height 1: 2*pi*r*(r+h) = 2*pi*1*2 = 4 * pi
        areaCalculator = AreaCalculator(1)
        self.assertAlmostEqual(areaCalculator.calculate_cylinder_area(1), 4 * math.pi)

    def test_calculate_cylinder_area_3(self):
        # Radius 3, height 2: 2*pi*3*(3+2) = 30 * pi
        areaCalculator = AreaCalculator(3)
        self.assertAlmostEqual(areaCalculator.calculate_cylinder_area(2), 30 * math.pi)

    def test_calculate_cylinder_area_4(self):
        # Fractional radius 0.5, height 4: 2*pi*0.5*(0.5+4) = 4.5 * pi
        areaCalculator = AreaCalculator(0.5)
        self.assertAlmostEqual(areaCalculator.calculate_cylinder_area(4), 4.5 * math.pi)

    def test_calculate_cylinder_area_5(self):
        # Specification says the return value is a float
        areaCalculator = AreaCalculator(2)
        self.assertIsInstance(areaCalculator.calculate_cylinder_area(3), float)

import unittest

import math

class AgentTest_calculate_sector_area(unittest.TestCase):

    def test_calculate_sector_area_1(self):
        # Docstring example: radius 2, angle pi gives 6.283185307179586 (2 * pi)
        areaCalculator = AreaCalculator(2)
        self.assertAlmostEqual(areaCalculator.calculate_sector_area(math.pi), 6.283185307179586)

    def test_calculate_sector_area_2(self):
        # Full angle 2*pi: sector is the whole circle, so area equals pi * r^2 (radius 3 gives 9 * pi)
        areaCalculator = AreaCalculator(3)
        self.assertAlmostEqual(areaCalculator.calculate_sector_area(2 * math.pi), 9 * math.pi)

    def test_calculate_sector_area_3(self):
        # Zero angle: sector has no area
        areaCalculator = AreaCalculator(5)
        self.assertAlmostEqual(areaCalculator.calculate_sector_area(0), 0)

    def test_calculate_sector_area_4(self):
        # Radius 3, angle pi/2: 0.5 * 9 * (pi/2) = 9 * pi / 4
        areaCalculator = AreaCalculator(3)
        self.assertAlmostEqual(areaCalculator.calculate_sector_area(math.pi / 2), 9 * math.pi / 4)

    def test_calculate_sector_area_5(self):
        # Specification says the return value is a float
        areaCalculator = AreaCalculator(2)
        self.assertIsInstance(areaCalculator.calculate_sector_area(math.pi), float)

import math

import unittest

class AgentTest_calculate_annulus_area(unittest.TestCase):

    def test_calculate_annulus_area_1(self):
        # Docstring example: inner radius 2, outer radius 3 gives 15.707963267948966 (5 * pi)
        areaCalculator = AreaCalculator(1)
        self.assertAlmostEqual(areaCalculator.calculate_annulus_area(2, 3), 15.707963267948966)

    def test_calculate_annulus_area_2(self):
        # Inner radius 1, outer radius 3: pi * (9 - 1) = 8 * pi
        areaCalculator = AreaCalculator(1)
        self.assertAlmostEqual(areaCalculator.calculate_annulus_area(1, 3), 8 * math.pi)

    def test_calculate_annulus_area_3(self):
        # Equal inner and outer radius: the ring has no width, so its area is 0
        areaCalculator = AreaCalculator(1)
        self.assertAlmostEqual(areaCalculator.calculate_annulus_area(2, 2), 0)

    def test_calculate_annulus_area_4(self):
        # Fractional radii 0.5 and 1.5: pi * (2.25 - 0.25) = 2 * pi
        areaCalculator = AreaCalculator(1)
        self.assertAlmostEqual(areaCalculator.calculate_annulus_area(0.5, 1.5), 2 * math.pi)

    def test_calculate_annulus_area_5(self):
        # Specification says the area is based on inner_radius and outer_radius,
        # so the result must not depend on self.radius
        areaCalculator_a = AreaCalculator(1)
        areaCalculator_b = AreaCalculator(10)
        self.assertAlmostEqual(
            areaCalculator_a.calculate_annulus_area(2, 3),
            areaCalculator_b.calculate_annulus_area(2, 3),
        )