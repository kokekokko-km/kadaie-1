import argparse

from .core import calculate_percentage


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="kadaie_1",
        description="Show the percentage of PDB SEQRES records with sequence length below or equal to a cutoff.",
    )
    parser.add_argument(
        "-i",
        "--input",
        required=True,
        type=str,
        help="Path to pdb_seqres.txt.gz",
    )
    parser.add_argument(
        "-l",
        "--limit",
        required=True,
        type=int,
        help="Residue-count cutoff",
    )
    return parser


def main() -> None:
    args = build_parser().parse_args()
    percentage = calculate_percentage(args.input, args.limit)
    print(f"{percentage:.6f}")


if __name__ == "__main__":
    main()
