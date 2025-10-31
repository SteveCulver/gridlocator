import unittest
from gridlocator import GridLocator

class TestGridLocator(unittest.TestCase):
    # invalid locator type - none
    def test_gridlocator_empty_locator(self):
        with self.assertRaises(TypeError) as e:
            gl = GridLocator(None)
        self.assertEqual(str(e.exception), "locator must be a string")

    # invalid locator type - non-string
    def test_gridlocator_nonstring_locator(self):
        with self.assertRaises(TypeError) as e:
            gl = GridLocator(123)
        self.assertEqual(str(e.exception), "locator must be a string")

    # invalid locator value - empty string
    def test_gridlocator_emptystr_locator(self):
        with self.assertRaises(ValueError) as e:
            gl = GridLocator("")
        self.assertEqual(str(e.exception), "locator must have a value")

    # invalid locator - incorrect number of characters
    def test_gridlocator_odd_locator(self):
        with self.assertRaises(ValueError) as e:
            gl = GridLocator("F")
        self.assertEqual(str(e.exception), "locator must contain an even number of characters")        

    # valid locator - 1 pairs
    def test_gridlocator_valid_locator_onepair(self):
        gl = GridLocator("FM")
        self.assertEqual("FM", gl.locator)

    # valid locator - 2 pairs
    def test_gridlocator_valid_locator_twopair(self):
        gl = GridLocator("FM18")
        self.assertEqual("FM18", gl.locator)

    # valid locator - 3 pairs
    def test_gridlocator_valid_locator_threepair(self):
        gl = GridLocator("FM18lv")
        self.assertEqual("FM18LV", gl.locator)

    # valid locator - 4 pairs
    def test_gridlocator_valid_locator_fourpair(self):
        gl = GridLocator("FM18lv53")
        self.assertEqual("FM18LV53", gl.locator)

    # valid locator - 5 pairs
    def test_gridlocator_valid_locator_fivepair(self):
        gl = GridLocator("FM18lv53SL")
        self.assertEqual("FM18LV53SL", gl.locator)

    # repr
    def test_gridlocator_repr(self):
        gl = GridLocator("FM18lv53SL")
        expected_string = f"GridLocator(FM18LV53SL)"
        self.assertEqual(expected_string, repr(gl))