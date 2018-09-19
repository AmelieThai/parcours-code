import unittest
from conversions_temperature import celsius_vers_fahrenheit, fahrenheit_vers_celsius

class ConversionsTests(unittest.TestCase):
    def test_points_connus(self):
        self.assertEqual(celsius_vers_fahrenheit(0), 32)
        self.assertEqual(celsius_vers_fahrenheit(100), 212)
        self.assertEqual(fahrenheit_vers_celsius(-40), -40)
    def test_aller_retour(self):
        for celsius in (-273.15, -18.2, 0, 37.5, 200):
            self.assertAlmostEqual(fahrenheit_vers_celsius(celsius_vers_fahrenheit(celsius)), celsius)
    def test_entrees_invalides(self):
        for value in (float('nan'), float('inf'), True, '12'):
            with self.assertRaises(ValueError): celsius_vers_fahrenheit(value)

if __name__ == '__main__': unittest.main()
