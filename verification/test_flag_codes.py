"""Exact regression checks; run with python -m unittest discover -s verification."""
import unittest

from verify_flag_codes import (
    build_seed,
    predicted_parameters,
    quantum_checks,
    seed_checks,
)


class FlagCodeTests(unittest.TestCase):
    def test_smallest_flag_seed(self):
        seed, result = seed_checks(2, all_actions=True)
        self.assertEqual((seed.n, seed.m), (3, 1))
        self.assertEqual(result["verified_seed_rank"], 1)
        self.assertEqual(result["verified_seed_distance"], 2)
        self.assertEqual(result["checked_seed_actions"], 6)
        quantum = quantum_checks(seed, 2)
        self.assertEqual(quantum["quantum_qubits"], 7)
        self.assertEqual(quantum["verified_logical_qubits"], 2)
        self.assertEqual(quantum["checked_quantum_actions"], 6)

    def test_three_logical_qubits(self):
        seed, result = seed_checks(3, all_actions=True)
        self.assertEqual((seed.n, seed.m), (42, 49))
        self.assertEqual(result["verified_seed_rank"], 39)
        self.assertEqual(result["verified_seed_distance"], 24)
        self.assertEqual(result["checked_seed_actions"], 168)
        quantum = quantum_checks(seed, 8)
        self.assertEqual(quantum["quantum_qubits"], 679)
        self.assertEqual(quantum["verified_logical_qubits"], 3)
        self.assertEqual((quantum["verified_rank_X"], quantum["verified_rank_Z"]), (382, 294))
        self.assertEqual(quantum["checked_quantum_actions"], 168)
        self.assertTrue(quantum["verified_exact_check_and_logical_actions"])

    def test_four_logical_qubits_seed(self):
        seed, result = seed_checks(4)
        self.assertEqual((len(seed.flags), seed.n, seed.m), (315, 945, 1365))
        self.assertEqual(result["verified_seed_rank"], 941)
        self.assertEqual(result["verified_seed_distance"], 504)
        self.assertEqual(result["seed_column_weight_max"], 4)
        self.assertEqual(result["checked_seed_actions"], 12)
        # Parameter-formula regression, not enumeration of quantum distance.
        p = predicted_parameters(seed, 16, result["verified_seed_distance"])
        self.assertEqual((p["qubits"], p["logical_qubits"], p["distance"]), (35595, 4, 16))

    def test_invalid_flag_dimension(self):
        with self.assertRaises(ValueError):
            build_seed(1)


if __name__ == "__main__":
    unittest.main()
