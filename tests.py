import unittest
import math

from circle import area as circ_area, perimeter as circ_per
from square import area as sq_area, perimeter as sq_per
from rectangle import area as rec_area, perimeter as rec_per
from triangle import area as tr_area, perimeter as tr_per

class CircleTestCase (unittest.TestCase):

    def test_area (self):
        res = circ_area(5)
        self.assertAlmostEqual (res, 25 * math.pi)
    def test_per(self):
        res = circ_per(5)
        self.assertAlmostEqual(res, 2 * math.pi * 5)

class SquareTestCase (unittest.TestCase):

    def test_area (self):
        res = sq_area(5)
        self.assertEqual (res, 25)
    def test_per(self):
        res = sq_per(5)
        self.assertEqual(res, 20)


class RectangleTestCase (unittest.TestCase):

    def test_area (self):
        res = rec_area(5, 10)
        self.assertEqual (res, 50)
    def test_per(self):
        res = rec_per(5, 10)
        self.assertEqual(res, 30)


class TriangleTestCase (unittest.TestCase):

    def test_area (self):
        res = tr_area(10, 5)
        self.assertEqual (res, 1/2 * 10 * 5)
    def test_per(self):
        res = tr_per(3, 4, 5)
        self.assertEqual(res, 12)


if __name__ == '__main__':
  unittest.main()