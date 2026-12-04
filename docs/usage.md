# Usage and Python API

## Command line

`trioprotac-inspect` accepts a single SMILES string or a user-provided SDF file.

```bash
trioprotac-inspect --smiles "CCO"
trioprotac-inspect --sdf your_molecules.sdf --output molecule_summary.csv
```

The CSV columns are `name`, `canonical_smiles`, `heavy_atoms`, `formal_charge`, `molecular_weight`, and `rotatable_bonds`. SDF record order is retained. Invalid molecular graphs raise explicit errors.

## Molecule handling

```python
from trioprotac_utils import canonical_smiles, molecule_summary, parse_smiles

canonical = canonical_smiles("OCC")
properties = molecule_summary(parse_smiles("CCO"))
```

Canonical SMILES retain specified stereochemistry. The reported properties are standard RDKit molecular descriptors.

## SDF input and output

```python
from trioprotac_utils.io import read_sdf, write_sdf

with open("your_molecules.sdf", "rb") as handle:
    molecules = read_sdf(handle)

with open("molecules_copy.sdf", "w") as handle:
    write_sdf(molecules, handle)
```

## Development checks

```bash
python -m unittest discover -s tests -v
```

The tests exercise standard small molecules and the documented input utilities.
