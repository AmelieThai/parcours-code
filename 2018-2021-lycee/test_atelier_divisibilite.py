import unittest
from atelier_divisibilite import est_divisible
from atelier_divisibilite import par_tous

class AtelierTests(unittest.TestCase):
    def test_divisible_reference(self):
        self.assertTrue(est_divisible(42,7)); self.assertFalse(est_divisible(43,7))
        self.assertTrue(est_divisible(-42,7))
    def test_divisible_contrats(self):
        self.assertTrue(est_divisible(0,5))
        for args in [(2,0),(True,2),(2,1.5)]:
            with self.assertRaises(ValueError): est_divisible(*args)

    def test_tous_reference(self):
        self.assertTrue(par_tous(60,[2,3,5])); self.assertFalse(par_tous(60,[2,7]))
        self.assertTrue(par_tous(3,[]))
    def test_tous_validation_meme_si_faux(self):
        with self.assertRaises(ValueError): par_tous(3,[2,0])
        with self.assertRaises(ValueError): par_tous(True,[])

if __name__ == "__main__": unittest.main()
