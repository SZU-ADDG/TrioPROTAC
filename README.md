<div align="center">

# TrioPROTAC

**Structure-guided linker design for complete PROTAC molecules**

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB)
![RDKit](https://img.shields.io/badge/Chemistry-RDKit-269B87)
![Release](https://img.shields.io/badge/Release-Initial-8A70A6)

[About](#overview) · [Research focus](#research-focus) · [Installation](#installation) · [Usage guide](docs/usage.md) · [Source](src/trioprotac_utils) · [Contact](mailto:jijunkai@szu.edu.cn)

</div>

## Overview

TrioPROTAC is a research framework for the structure-guided design of complete proteolysis-targeting chimeras (PROTACs). A PROTAC connects a ligand for a protein of interest to a ligand for an E3 ubiquitin ligase. The linker must join these two molecular endpoints within the space available at the protein interface.

Choosing the binding ligands leaves a substantial molecular design problem. Changes in linker length, ring systems, and attachment paths produce different ways to connect the same endpoints. Computational design can help explore these alternatives and supply distinct complete molecules for subsequent evaluation.

Our research focuses on expanding the set of chemically distinct, structurally feasible PROTAC designs under a finite computational budget. The aim is to give researchers more linker choices for a specified protein pair while retaining the required ligand endpoints.

## Research focus

| Design objective | Why it matters |
|---|---|
| Complete PROTAC molecules | Evaluate each proposed linker in the context of both binding ligands |
| Endpoint preservation | Retain the specified ligands and their attachment requirements |
| Protein-interface geometry | Account for the space between the target protein and the E3 ligase |
| Distinct linker choices | Explore different chain lengths, ring systems, and connecting paths |
| Efficient exploration | Make productive use of limited molecular preparation and evaluation budgets |

These objectives guide the research project. The software currently available in this repository is described below.

## Software in this release

This initial release provides working molecular input utilities built with RDKit. They support routine preparation and inspection of user-provided molecules through a command-line tool and a Python API.

| Utility | Capability |
|---|---|
| SMILES validation | Parse and sanitize molecular graphs with RDKit |
| Canonicalization | Produce canonical isomeric SMILES while preserving stereochemistry |
| Molecular summaries | Report molecular weight, heavy-atom count, formal charge, and rotatable bonds |
| SDF input and output | Read and write molecular records with explicit input errors |
| Batch inspection | Export structured CSV summaries for user-provided molecules |

## Installation

Use Python 3.11 or newer.

```bash
python -m pip install .
```

## Quick start

Inspect a SMILES string:

```bash
trioprotac-inspect --smiles "CCO"
```

Inspect your own SDF file and save a CSV summary:

```bash
trioprotac-inspect --sdf your_molecules.sdf --output molecule_summary.csv
```

The module entrypoint is also available as `python -m trioprotac_utils`.

Use the same functions in Python:

```python
from trioprotac_utils import canonical_smiles, molecule_summary, parse_smiles

canonical = canonical_smiles("OCC")
properties = molecule_summary(parse_smiles("CCO"))
```

Molecular summaries include canonical isomeric SMILES, heavy-atom count, formal charge, molecular weight, and rotatable-bond count. Specified stereochemistry is retained during canonicalization. See the [usage guide](docs/usage.md) for SDF handling and the complete input and output conventions.

## Repository guide

| Location | Contents |
|---|---|
| [`src/trioprotac_utils/`](src/trioprotac_utils) | Molecular handling functions, file input and output, and the CLI |
| [`docs/usage.md`](docs/usage.md) | Command-line examples and Python API usage |
| [`tests/`](tests) | Executable software tests using standard small molecules |
| [`pyproject.toml`](pyproject.toml) | Package metadata, dependencies, and installation settings |

## Development

```bash
python -m unittest discover -s tests -v
```

Tests cover molecular parsing, canonicalization, stereochemistry, SDF round trips, CSV output, and invalid-input handling using standard small molecules.

## Release information

The current release focuses on molecular input handling. Additional research components will be added in a later author-approved release following manuscript acceptance.

## Links

- [Usage and API](docs/usage.md)
- [RDKit documentation](https://www.rdkit.org/docs/)
- [Issue tracker](https://github.com/SZU-ADDG/TrioPROTAC/issues)
- [Contact the project](mailto:jijunkai@szu.edu.cn)
