import math
import unittest
from ordonnancement_machines import ordonnancer


class MachinesTests(unittest.TestCase):
    def test_reference_et_conservation_taches(self):
        affectations, charges = ordonnancer([4, 3, 3, 2], 2)
        self.assertEqual(charges, [6, 6])
        self.assertEqual(sorted(i for machine in affectations for i, _ in machine), [0, 1, 2, 3])

    def test_vide_une_machine_et_heuristique_non_optimale(self):
        self.assertEqual(ordonnancer([], 2), ([[], []], [0, 0]))
        self.assertEqual(ordonnancer([1, 2, 3], 1)[1], [6])
        self.assertEqual(max(ordonnancer([3, 3, 2, 2, 2], 2)[1]), 7)

    def test_validation(self):
        for durees, machines in [([1], 0), ([-1], 2), ([math.nan], 2), ([1], True)]:
            with self.assertRaises(ValueError):
                ordonnancer(durees, machines)


if __name__ == "__main__":
    unittest.main()
