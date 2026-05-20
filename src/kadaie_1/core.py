import gzip
from pathlib import Path


def _iter_fasta_lengths(file_path: str) -> int:
    current_length = 0

    with gzip.open(file_path, mode="rt", encoding="utf-8") as handle:
        for raw_line in handle:
            line = raw_line.strip()
            if not line:
                continue

            if line.startswith(">"):
                if current_length:
                    yield current_length
                current_length = 0
                continue

            current_length += len(line)

    if current_length:
        yield current_length


def calculate_percentage(file_path: str, cutoff: int) -> float:
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Input file not found: {file_path}")
    if cutoff < 0:
        raise ValueError("Cutoff must be 0 or greater.")

    total_records = 0
    matched_records = 0

    for sequence_length in _iter_fasta_lengths(str(path)):
        total_records += 1
        if sequence_length <= cutoff:
            matched_records += 1

    if total_records == 0:
        raise ValueError("No FASTA records were found in the input file.")

    return matched_records / total_records * 100.0
