import csv
from typing import BinaryIO, Iterable, TextIO

from rdkit import Chem


SUMMARY_FIELDS = (
    "name", "canonical_smiles", "heavy_atoms", "formal_charge", "molecular_weight", "rotatable_bonds",
)


def read_sdf(stream: BinaryIO) -> list[Chem.Mol]:
    molecules = []
    supplier = Chem.ForwardSDMolSupplier(stream, sanitize=True, removeHs=False, strictParsing=True)
    for index, molecule in enumerate(supplier, 1):
        if molecule is None or molecule.GetNumAtoms() == 0:
            raise ValueError(f"Invalid SDF molecule at record {index}")
        molecules.append(molecule)
    if not molecules:
        raise ValueError("The SDF input contains no molecules")
    return molecules


def write_sdf(molecules: Iterable[Chem.Mol], stream: TextIO) -> None:
    count = 0
    with Chem.SDWriter(stream) as writer:
        for molecule in molecules:
            if molecule is None or molecule.GetNumAtoms() == 0:
                raise ValueError("Cannot write an empty molecule")
            Chem.SanitizeMol(molecule)
            writer.write(molecule)
            count += 1
    if not count:
        raise ValueError("No molecules were supplied for SDF output")


def write_summary_csv(rows: Iterable[dict], stream: TextIO) -> None:
    writer = csv.DictWriter(stream, fieldnames=SUMMARY_FIELDS, lineterminator="\n")
    writer.writeheader()
    count = 0
    for row in rows:
        writer.writerow(row)
        count += 1
    if not count:
        raise ValueError("No molecule summaries were supplied")
