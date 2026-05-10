import random


def generate_sequence(length: int) -> str:
    """Returns a random DNA sequence of the specified length.

    Uses the random module to pick from {A, C, G, T} for each position.
    """
    nucleotides = ['A', 'C', 'G', 'T']
    return ''.join(random.choice(nucleotides) for _ in range(length))


def calculate_stats(sequence: str) -> dict:
    """Returns a dictionary of sequence statistics.

    Keys: 'A', 'C', 'G', 'T' (float values, %),
          'GC' (float value, %).
    Only uppercase nucleotides are counted — embedded name letters are ignored.
    """
    # Filter to only biological nucleotides (uppercase)
    bio_seq = [ch for ch in sequence if ch in ('A', 'C', 'G', 'T')]
    total = len(bio_seq)

    if total == 0:
        return {'A': 0.0, 'C': 0.0, 'G': 0.0, 'T': 0.0, 'GC': 0.0}

    counts = {'A': 0, 'C': 0, 'G': 0, 'T': 0}
    for nucleotide in bio_seq:
        counts[nucleotide] += 1

    stats = {base: round((count / total) * 100, 2) for base, count in counts.items()}
    stats['GC'] = round(((counts['G'] + counts['C']) / total) * 100, 2)

    return stats