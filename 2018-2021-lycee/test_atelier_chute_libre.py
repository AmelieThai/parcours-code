import unittest
from atelier_chute_libre import temps_chute


class AtelierTests(unittest.TestCase):
    def test_temps_reference(self): self.assertEqual(temps_chute(20,10),2)
    def test_temps_zero_et_erreurs(self):
        self.assertEqual(temps_chute(0),0)
        for args in [(-1,10),(1,0),(float('nan'),10)]:
            with self.assertRaises(ValueError): temps_chute(*args)

if __name__ == "__main__": unittest.main()
