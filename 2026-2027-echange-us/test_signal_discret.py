import math
import unittest

from signal_discret import dft, spectre_unilateral


class SignalDiscretTests(unittest.TestCase):
    def test_impulsion_et_constante(self):
        for coefficient in dft([1, 0, 0, 0]):
            self.assertAlmostEqual(coefficient.real, 1)
            self.assertAlmostEqual(coefficient.imag, 0)
        coefficients = dft([3] * 5)
        self.assertAlmostEqual(coefficients[0].real, 15)
        for coefficient in coefficients[1:]:
            self.assertLess(abs(coefficient), 1e-12)

    def test_parseval(self):
        signal = [2, -1, 4, 0.5, -3]
        energie_temps = sum(x * x for x in signal)
        energie_frequence = sum(abs(x) ** 2 for x in dft(signal)) / len(signal)
        self.assertAlmostEqual(energie_temps, energie_frequence)

    def test_frequence_et_amplitude_connues(self):
        signal = [2 * math.cos(2 * math.pi * 3 * n / 24) for n in range(24)]
        spectre = spectre_unilateral(signal, 48)
        frequence, amplitude = max(spectre, key=lambda p: p[1])
        self.assertEqual(frequence, 6)
        self.assertAlmostEqual(amplitude, 2)

    def test_continue_nyquist_et_effectif_impair(self):
        self.assertAlmostEqual(spectre_unilateral([3] * 8, 8)[0][1], 3)
        self.assertAlmostEqual(spectre_unilateral([1, -1] * 4, 8)[-1][1], 1)
        signal = [math.cos(2 * math.pi * 2 * n / 5) for n in range(5)]
        self.assertAlmostEqual(spectre_unilateral(signal, 5)[-1][1], 1)

    def test_entrees_invalides(self):
        for signal in ([], [math.nan], [math.inf]):
            with self.assertRaises(ValueError):
                dft(signal)
        for fs in (0, -1, math.nan, math.inf):
            with self.assertRaises(ValueError):
                spectre_unilateral([1], fs)


if __name__ == "__main__":
    unittest.main()
