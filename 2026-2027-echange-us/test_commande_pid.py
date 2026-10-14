import math
import unittest
from commande_pid import PID


class PIDTests(unittest.TestCase):
    def test_proportionnel_et_saturation(self):
        pid = PID(2, 0, 0, -5, 5)
        self.assertEqual(pid.avancer(1, 0.1), 2)
        self.assertEqual(pid.avancer(4, 0.1), 5)
        self.assertEqual(pid.avancer(-4, 0.1), -5)

    def test_integrale_derivee_et_anti_windup(self):
        pid = PID(0, 1, 0, -10, 10)
        self.assertEqual(pid.avancer(2, 0.5), 1)
        self.assertEqual(pid.avancer(2, 0.5), 2)
        derive = PID(0, 0, 1, -100, 100)
        self.assertEqual(derive.avancer(2, 0.5), 0)
        self.assertEqual(derive.avancer(3, 0.5), 2)
        sature = PID(1, 1, 0, -1, 1)
        for _ in range(20):
            sature.avancer(10, 0.1)
        self.assertEqual(sature.integrale, 0)
        self.assertEqual(sature.avancer(0, 0.1), 0)

    def test_invalides(self):
        with self.assertRaises(ValueError):
            PID(-1, 0, 0)
        with self.assertRaises(ValueError):
            PID(1, 0, 0).avancer(1, 0)
        with self.assertRaises(ValueError):
            PID(1, 0, 0).avancer(math.nan, 0.1)


if __name__ == "__main__":
    unittest.main()
