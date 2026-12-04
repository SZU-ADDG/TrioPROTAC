<div align="center">

# TrioPROTAC

**Molecular input utilities for computational PROTAC research**

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB)
![RDKit](https://img.shields.io/badge/Chemistry-RDKit-269B87)
![Release](https://img.shields.io/badge/Release-Initial-8A70A6)

[Usage guide](docs/usage.md) · [Source](src/trioprotac_utils) · [Tests](tests) · [Issues](https://github.com/SZU-ADDG/TrioPROTAC/issues) · [Contact](mailto:jijunkai@szu.edu.cn)

</div>

## Overview

TrioPROTAC is a research project on computational PROTAC design. This initial software release provides practical utilities for preparing and inspecting molecular inputs.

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

The module entrypoint is also available as `python -m trioprotac_utils`. See the [usage guide](docs/usage.md) for the Python API and input formats.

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
