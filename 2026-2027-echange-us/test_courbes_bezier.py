import math
import unittest
from courbes_bezier import point_bezier


class BezierTests(unittest.TestCase):
    def test_lineaire_et_quadratique(self):
        self.assertEqual(point_bezier([(0, 0), (4, 8)], 0.25), (1, 2))
        self.assertEqual(point_bezier([(0, 0), (1, 2), (2, 0)], 0.5), (1, 1))

    def test_extremites_singleton_et_boite_englobante(self):
        points = [(0, 1), (3, -2), (6, 4)]
        self.assertEqual(point_bezier(points, 0), points[0])
        self.assertEqual(point_bezier(points, 1), points[-1])
        self.assertEqual(point_bezier([(2, 3)], 0.4), (2, 3))
        for i in range(21):
            x, y = point_bezier(points, i / 20)
            self.assertTrue(0 <= x <= 6 and -2 <= y <= 4)

    def test_invalides(self):
        for points, t in [([], 0.5), ([(0, 0)], -0.1), ([(0, math.nan)], 0.5), ([(0, 1, 2)], 0.5)]:
            with self.assertRaises(ValueError):
                point_bezier(points, t)


if __name__ == "__main__":
    unittest.main()
