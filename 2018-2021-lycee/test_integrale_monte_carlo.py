import unittest
from integrale_monte_carlo import estimer_integrale


class MonteCarloTests(unittest.TestCase):
    def test_constante_et_bornes(self):
        self.assertAlmostEqual(estimer_integrale(lambda x:3,2,5,100),9)
        self.assertAlmostEqual(estimer_integrale(lambda x:3,5,2,100),-9)
        self.assertEqual(estimer_integrale(lambda x:x,2,2),0)

    def test_precision_et_graine(self):
        resultat=estimer_integrale(lambda x:x*x,0,1,30000,10)
        self.assertAlmostEqual(resultat,1/3,delta=.01)
        self.assertEqual(resultat,estimer_integrale(lambda x:x*x,0,1,30000,10))

    def test_entrees_invalides(self):
        with self.assertRaises(ValueError): estimer_integrale(lambda x:x,0,1,0)
        with self.assertRaises(ValueError): estimer_integrale(lambda x:x,0,float('inf'))
        with self.assertRaises(ValueError): estimer_integrale(lambda x:float('nan'),0,1)


if __name__ == '__main__': unittest.main()
