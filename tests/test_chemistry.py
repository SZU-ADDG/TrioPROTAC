import unittest

from trioprotac_utils import canonical_smiles, molecule_summary, parse_smiles


class ChemistryTests(unittest.TestCase):
    def test_equivalent_smiles_have_the_same_canonical_form(self):
        self.assertEqual(canonical_smiles("OCC"), canonical_smiles("CCO"))

    def test_ethanol_properties(self):
        result = molecule_summary(parse_smiles("CCO"))
        self.assertEqual(result["heavy_atoms"], 3)
        self.assertEqual(result["formal_charge"], 0)
        self.assertAlmostEqual(result["molecular_weight"], 46.069, places=3)

    def test_enantiomers_remain_distinct(self):
        left = canonical_smiles("N[C@H](C)C(=O)O")
        right = canonical_smiles("N[C@@H](C)C(=O)O")
        self.assertNotEqual(left, right)

    def test_invalid_input_fails(self):
        with self.assertRaises(ValueError):
            parse_smiles("")
        with self.assertRaises(ValueError):
            parse_smiles("C1CCC")


if __name__ == "__main__":
    unittest.main()
