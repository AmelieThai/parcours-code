import unittest
from atelier_rectangle import aire


class AtelierTests(unittest.TestCase):
    def test_aire_reference(self): self.assertEqual(aire(3,4),12)
    def test_aire_bords(self):
        self.assertEqual(aire(0,4),0)
        for a,b in [(-1,2),(2,float('inf'))]:
            with self.assertRaises(ValueError): aire(a,b)

if __name__ == "__main__": unittest.main()
