import unittest
from atelier_compressions_rle import encoder

class AtelierTests(unittest.TestCase):

    def test_encoder_reference(self):
        self.assertEqual(encoder('aaabb'), [('a', 3), ('b', 2)])
if __name__ == '__main__':
    unittest.main()
