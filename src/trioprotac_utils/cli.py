import argparse
from pathlib import Path
import sys

from .chemistry import molecule_summary, parse_smiles
from .io import read_sdf, write_summary_csv


def main():
    parser = argparse.ArgumentParser(description="Inspect molecular inputs with RDKit")
    inputs = parser.add_mutually_exclusive_group(required=True)
    inputs.add_argument("--smiles", help="A single SMILES string")
    inputs.add_argument("--sdf", type=Path, help="A user-provided SDF file")
    parser.add_argument("--output", type=Path, help="CSV destination; default is standard output")
    args = parser.parse_args()
    try:
        if args.smiles is not None:
            molecules = [parse_smiles(args.smiles)]
        else:
            with args.sdf.open("rb") as handle:
                molecules = read_sdf(handle)
        rows = [molecule_summary(molecule) for molecule in molecules]
    except (ValueError, OSError) as error:
        parser.error(str(error))
    if args.output is None:
        write_summary_csv(rows, sys.stdout)
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("w", newline="", encoding="utf-8") as handle:
            write_summary_csv(rows, handle)
