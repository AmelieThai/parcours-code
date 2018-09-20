import unittest
from atelier_horloge import formater

class AtelierTests(unittest.TestCase):

    def test_format_reference(self):
        self.assertEqual(formater(1501), '01:01')
        self.assertEqual(formater(1439), '23:59')
if __name__ == '__main__':
    unittest.main()
