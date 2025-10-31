import unittest
from gridlocator import GridLocator
from coordinate import Coordinate
from converter import (
    coordinate_to_gridlocator,
    gridlocator_to_coordinate
)

class TestConverter(unittest.TestCase):
    # grid locator to lat, long
    def test_valid_grid_locator_w8bh(self):
        gl = GridLocator("FM18lv53sl")
        result = gridlocator_to_coordinate(gl)
        expectedCoordinate = Coordinate(38.889422, -77.035426)
        self.assertEqual(expectedCoordinate, result)

    def test_valid_grid_locator_munich(self):
        gl = GridLocator("JN58td")
        result = gridlocator_to_coordinate(gl)
        expectedCoordinate = Coordinate(48.125001, 11.583327)
        self.assertEqual(expectedCoordinate, result)

    def test_valid_grid_locator_montevideo(self):
        gl = GridLocator("GF15vc")
        result = gridlocator_to_coordinate(gl)
        expectedCoordinate = Coordinate(-34.916666, -56.250007)
        self.assertEqual(expectedCoordinate, result)        

    # coordinate to gridlocator
    def test_coordinate_to_gridlocator_valid_munich(self):
        coord = Coordinate(lat=48.14666, long=11.60833)
        result = coordinate_to_gridlocator(coord)
        expected_gl = GridLocator("JN58td")
        self.assertEqual(expected_gl, result)

    def test_coordinate_to_gridlocator_valid_montevideo(self):
        coord = Coordinate(lat=-34.91, long=-56.21166)
        result = coordinate_to_gridlocator(coord)
        expected_gl = GridLocator("GF15vc")
        self.assertEqual(expected_gl, result)

    def test_coordinate_to_gridlocator_valid_dc(self):
        coord = Coordinate(lat=38.92, long=-77.065)
        result = coordinate_to_gridlocator(coord)
        expected_gl = GridLocator("FM18lw")
        self.assertEqual(expected_gl, result)

    def test_coordinate_to_gridlocator_valid_wellington(self):
        coord = Coordinate(lat=-41.28333, long=174.745)
        result = coordinate_to_gridlocator(coord)
        expected_gl = GridLocator("RE78ir")
        self.assertEqual(expected_gl, result)             

    def test_coordinate_to_gridlocator_valid_w1aw(self):
        coord = Coordinate(lat=41.714775, long=-72.727260)
        result = coordinate_to_gridlocator(coord)
        expected_gl = GridLocator("FN31pr")
        self.assertEqual(expected_gl, result) 