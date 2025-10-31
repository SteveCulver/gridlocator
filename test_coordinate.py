import unittest
from coordinate import Coordinate

class TestCoordinate(unittest.TestCase):
    # invalid lat value (outside of range)
    def test_invalid_lat_value_outside_range(self):
        with self.assertRaises(ValueError) as e:
            coord = Coordinate(lat=100, long=0)
        self.assertEqual(str(e.exception), "lat must be between -90d and 90d")

    # invalid lat type (None, string, etc)
    def test_invalid_lat_value_none(self):
        with self.assertRaises(TypeError) as e:
            coord = Coordinate(lat=None, long=0)
        self.assertEqual(str(e.exception), "lat must be a number")

    def test_invalid_lat_value_str(self):
        with self.assertRaises(TypeError) as e:
            coord = Coordinate(lat="45", long=0)
        self.assertEqual(str(e.exception), "lat must be a number")        
    
    # invalid long value (outside of range)
    def test_invalid_long_value_outside_range(self):
        with self.assertRaises(ValueError) as e:
            coord = Coordinate(lat=0, long=190)
        self.assertEqual(str(e.exception), "long must be between -180d and 180d")

    # invalid long type (None, string, etc)
    def test_invalid_long_value_none(self):
        with self.assertRaises(TypeError) as e:
            coord = Coordinate(lat=0, long=None)
        self.assertEqual(str(e.exception), "long must be a number")

    def test_invalid_long_value_str(self):
        with self.assertRaises(TypeError) as e:
            coord = Coordinate(lat=0, long="120")
        self.assertEqual(str(e.exception), "long must be a number")   

    # valid lat value, valid long value
    def test_valid_lat_long(self):
        coord = Coordinate(lat = 15, long=100)
        self.assertEqual(coord.lat, 15)
        self.assertEqual(coord.long, 100)

    # repr
    def test_repr_default(self):
        coord = Coordinate(lat = 10, long=180)
        self.assertEqual(repr(coord), "Coordinate(10, 180)")

