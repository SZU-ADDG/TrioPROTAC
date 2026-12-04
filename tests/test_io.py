import csv
from io import BytesIO, StringIO
import unittest

from trioprotac_utils import canonical_smiles, molecule_summary, parse_smiles
from trioprotac_utils.io import read_sdf, write_sdf, write_summary_csv


class MolecularIOTests(unittest.TestCase):
    def test_sdf_round_trip(self):
        molecules = [parse_smiles("CCO"), parse_smiles("c1ccccc1")]
        text = StringIO()
        write_sdf(molecules, text)
        recovered = read_sdf(BytesIO(text.getvalue().encode("utf-8")))
        self.assertEqual(len(recovered), 2)
        self.assertEqual(molecule_summary(recovered[0])["canonical_smiles"], canonical_smiles("CCO"))
        self.assertEqual(molecule_summary(recovered[1])["heavy_atoms"], 6)

    def test_csv_has_one_row_per_molecule(self):
        output = StringIO()
        write_summary_csv([molecule_summary(parse_smiles("CCO"))], output)
        rows = list(csv.DictReader(StringIO(output.getvalue())))
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["canonical_smiles"], "CCO")

    def test_empty_sdf_fails(self):
        with self.assertRaises(ValueError):
            read_sdf(BytesIO(b""))


if __name__ == "__main__":
    unittest.main()
