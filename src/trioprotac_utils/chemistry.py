from rdkit import Chem
from rdkit.Chem import Descriptors, Lipinski


def parse_smiles(smiles: str) -> Chem.Mol:
    if not isinstance(smiles, str) or not smiles.strip():
        raise ValueError("A nonempty SMILES string is required")
    molecule = Chem.MolFromSmiles(smiles, sanitize=True)
    if molecule is None or molecule.GetNumAtoms() == 0:
        raise ValueError("Invalid SMILES molecular graph")
    return molecule


def canonical_smiles(smiles: str) -> str:
    return Chem.MolToSmiles(parse_smiles(smiles), canonical=True, isomericSmiles=True)


def molecule_summary(molecule: Chem.Mol) -> dict:
    if molecule is None or molecule.GetNumAtoms() == 0:
        raise ValueError("A nonempty molecule is required")
    Chem.SanitizeMol(molecule)
    return {
        "name": molecule.GetProp("_Name") if molecule.HasProp("_Name") else "",
        "canonical_smiles": Chem.MolToSmiles(molecule, canonical=True, isomericSmiles=True),
        "heavy_atoms": molecule.GetNumHeavyAtoms(),
        "formal_charge": Chem.GetFormalCharge(molecule),
        "molecular_weight": float(Descriptors.MolWt(molecule)),
        "rotatable_bonds": int(Lipinski.NumRotatableBonds(molecule)),
    }
