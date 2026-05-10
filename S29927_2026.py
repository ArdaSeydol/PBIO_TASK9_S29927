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

def validate_positive_int(prompt: str, min_val: int = 1, max_val: int = 100_000) -> int:
    """Gets an integer from the user within [min_val, max_val].

    Keeps prompting on invalid input instead of raising an exception.
    """
    while True:
        raw = input(prompt)
        try:
            value = int(raw)
            if min_val <= value <= max_val:
                return value
            print(f"Error: value must be an integer in the range [{min_val}, {max_val}].")
        except ValueError:
            print(f"Error: value must be an integer in the range [{min_val}, {max_val}].")


def format_fasta(seq_id: str, description: str, sequence: str, line_width: int = 80) -> str:
    """Returns a formatted FASTA record as a string.

    Header format: >{seq_id} {description}
    Sequence is wrapped at line_width characters per line.
    """
    if description:
        header = f">{seq_id} {description}"
    else:
        header = f">{seq_id}"
    lines = [sequence[i:i + line_width] for i in range(0, len(sequence), line_width)]

    return header + '\n' + '\n'.join(lines) + '\n'
