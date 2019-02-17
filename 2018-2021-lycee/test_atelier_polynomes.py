import unittest
from atelier_polynomes import evaluer

class AtelierTests(unittest.TestCase):

    def test_horner_reference(self):
        self.assertEqual(evaluer([1, 2, 3], 2), 17)
if __name__ == '__main__':
    unittest.main()
