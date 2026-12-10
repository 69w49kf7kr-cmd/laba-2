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

    def test_aoaao(self):
        self.assertAlmostEqual(circ_area(4.5), 20.25 * math.pi)
        self.assertAlmostEqual(circ_per(4.5), 9 * math.pi)

    def test_zero(self):
        self.assertEqual(circ_area(0), 0)
        self.assertEqual(circ_per(0), 0)

class SquareTestCase (unittest.TestCase):

    def test_area (self):
        res = sq_area(5)
        self.assertEqual (res, 25)
    def test_per(self):
        res = sq_per(5)
        self.assertEqual(res, 20)

    def test_aoaao(self):
        self.assertEqual(sq_area(4.5), 20.25)
        self.assertEqual(sq_per(4.5), 18)

    def test_zero(self):
        self.assertEqual(sq_area(0), 0)
        self.assertEqual(sq_per(0), 0)


class RectangleTestCase (unittest.TestCase):

    def test_area (self):
        res = rec_area(5, 10)
        self.assertEqual (res, 50)
    def test_per(self):
        res = rec_per(5, 10)
        self.assertEqual(res, 30)

    def test_aoaao(self):
        self.assertEqual(rec_area(9, 13.5), 121.5)
        self.assertEqual(rec_per(9, 13.5), 45)

    def test_zero(self):
        self.assertEqual(rec_area(0, 5), 0)
        self.assertEqual(rec_area(5, 0), 0)
        self.assertEqual(rec_per(0, 5), 10)
        self.assertEqual(rec_per(5, 0), 10)


class TriangleTestCase (unittest.TestCase):

    def test_area (self):
        res = tr_area(10, 5)
        self.assertEqual (res, 1/2 * 10 * 5)
    def test_per(self):
        res = tr_per(3, 4, 5)
        self.assertEqual(res, 12)

    def test_aoaao(self):
        self.assertEqual(tr_area(13.5, 18), 121.5)
        self.assertEqual(tr_per(13.5, 18, 22.5), 54)

    def test_wrong(self):
        self.assertEqual(tr_area(4, 0), 0)
        self.assertEqual(tr_area(0, 4), 0)
        self.assertEqual(tr_per(0, 4, 4), 8)


if __name__ == '__main__':
  unittest.main()