import unittest


import unittest

class AgentTest_interpolate_1d(unittest.TestCase):

    def test_interpolate_1d_1(self):
        # Docstring example: identity data, interpolating at midpoints
        result = Interpolation.interpolate_1d([1, 2, 3], [1, 2, 3], [1.5, 2.5])
        self.assertEqual(len(result), 2)
        self.assertAlmostEqual(result[0], 1.5)
        self.assertAlmostEqual(result[1], 2.5)

    def test_interpolate_1d_2(self):
        # Return value is a list with one y-coordinate per interpolation point
        result = Interpolation.interpolate_1d([1, 2, 3], [1, 2, 3], [1.2, 1.7, 2.9])
        self.assertIsInstance(result, list)
        self.assertEqual(len(result), 3)

    def test_interpolate_1d_3(self):
        # Linear data (y = 2x) with non-uniform spacing between data points
        result = Interpolation.interpolate_1d([0, 1, 3], [0, 2, 6], [0.5, 2])
        self.assertEqual(len(result), 2)
        self.assertAlmostEqual(result[0], 1.0)
        self.assertAlmostEqual(result[1], 4.0)

    def test_interpolate_1d_4(self):
        # Piecewise linear data: values lie on straight segments between nodes
        result = Interpolation.interpolate_1d([0, 2, 4], [0, 4, 0], [1, 3])
        self.assertEqual(len(result), 2)
        self.assertAlmostEqual(result[0], 2.0)
        self.assertAlmostEqual(result[1], 2.0)

    def test_interpolate_1d_5(self):
        # Interpolation points coinciding with data points return the data y-values
        result = Interpolation.interpolate_1d([1, 2, 3], [10, 20, 30], [1, 2, 3])
        self.assertEqual(len(result), 3)
        self.assertAlmostEqual(result[0], 10.0)
        self.assertAlmostEqual(result[1], 20.0)
        self.assertAlmostEqual(result[2], 30.0)

import unittest

class AgentTest_interpolate_2d(unittest.TestCase):

    def test_interpolate_2d_1(self):
        # Docstring example: bilinear interpolation at two midpoints of a 3x3 grid
        result = Interpolation.interpolate_2d(
            [1, 2, 3], [1, 2, 3], [[1, 2, 3], [4, 5, 6], [7, 8, 9]],
            [1.5, 2.5], [1.5, 2.5])
        self.assertEqual(len(result), 2)
        self.assertAlmostEqual(result[0], 3.0)
        self.assertAlmostEqual(result[1], 7.0)

    def test_interpolate_2d_2(self):
        # Return value is a list with one z-coordinate per interpolation point
        result = Interpolation.interpolate_2d(
            [1, 2, 3], [1, 2, 3], [[1, 2, 3], [4, 5, 6], [7, 8, 9]],
            [1.2, 1.7, 2.9], [1.1, 2.4, 2.8])
        self.assertIsInstance(result, list)
        self.assertEqual(len(result), 3)

    def test_interpolate_2d_3(self):
        # Interpolation points coinciding with grid nodes return the z-values at those nodes
        # (symmetric grid, so the result does not depend on how z is oriented)
        z = [[1, 2, 3], [2, 5, 6], [3, 6, 9]]
        result = Interpolation.interpolate_2d(
            [1, 2, 3], [1, 2, 3], z,
            [1, 2, 3, 1, 3], [1, 2, 3, 3, 1])
        self.assertEqual(len(result), 5)
        self.assertAlmostEqual(result[0], 1.0)
        self.assertAlmostEqual(result[1], 5.0)
        self.assertAlmostEqual(result[2], 9.0)
        self.assertAlmostEqual(result[3], 3.0)
        self.assertAlmostEqual(result[4], 3.0)

    def test_interpolate_2d_4(self):
        # Data lying on the plane z = x + y is reproduced exactly by bilinear interpolation
        # (symmetric grid: x = y = [0, 1, 3] and z[i][j] = x[i] + x[j])
        coords = [0, 1, 3]
        z = [[a + b for b in coords] for a in coords]
        result = Interpolation.interpolate_2d(
            coords, coords, z,
            [0.5, 2], [2.0, 1])
        self.assertEqual(len(result), 2)
        self.assertAlmostEqual(result[0], 2.5)
        self.assertAlmostEqual(result[1], 3.0)

    def test_interpolate_2d_5(self):
        # Constant data interpolates to the same constant everywhere inside the grid
        z = [[4.0, 4.0, 4.0], [4.0, 4.0, 4.0], [4.0, 4.0, 4.0]]
        result = Interpolation.interpolate_2d(
            [1, 2, 3], [1, 2, 3], z,
            [1.5, 2.2], [2.7, 1.1])
        self.assertEqual(len(result), 2)
        self.assertAlmostEqual(result[0], 4.0)
        self.assertAlmostEqual(result[1], 4.0)