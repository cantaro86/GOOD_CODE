# Some testing examples
# Using unittest
#
# For using nose uncomment the relevant parts

import unittest

from .rectangle import Rectangle
from .rectangle import area_rect

# from nose2.tools import params


def test_area():
    assert area_rect(4, 5) == 20, "Should be 20"


class TestArea(unittest.TestCase):
    # Use setUp or setUpClass to initialize the object.
    # setUp is called for each test. setUpClass only one time.

    def setUp(self):
        self.rectangle = Rectangle(8, 2)
        print("number of calls", Rectangle.call_number)

    # @classmethod
    # def setUpClass(self):
    #     self.rectangle = Rectangle(8, 2)
    #     print("number of calls", Rectangle.call_number)

    def test_area_unit1(self):
        self.assertEqual(area_rect(2, 3), 6, "Should be 6")

    def test_area_unit2(self):
        self.assertNotEqual(area_rect(5, 3), 14, "The area is 15")

    # @params((1, 2), (2, 3), (4, 5))
    # def test_area_nose(self, a, b):
    #     assert area_rect(a, b) == a * b, f"Should be {a*b}"

    def test_area_setup(self):
        self.assertEqual(self.rectangle.area(), 16, "The area is wrong.")

    def test_perimeter_setup(self):
        self.assertEqual(self.rectangle.perimeter(), 20, "The perimeter is wrong.")


if __name__ == "__main__":
    test_area()
    print("Basic test passed")
    unittest.main()

    # import nose2
    # nose2.main()  # we use nose2 instead of unittest to use the decorator
