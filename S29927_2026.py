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

def insert_name(sequence: str, name: str) -> str:
    """Inserts a name at a random position in the sequence.
    Name is written in lowercase so it is visually distinct from
    uppercase nucleotides and does not affect statistics.
    """
    position = random.randint(0, len(sequence))
    return sequence[:position] + name.lower() + sequence[position:]


def main():
    """Orchestrates user input, sequence generation, and file output."""
    length = validate_positive_int("Enter sequence length: ")
    seq_id = ""
    while not seq_id or any(ch.isspace() for ch in seq_id):
        seq_id = input("Enter sequence ID: ")
        if any(ch.isspace() for ch in seq_id):
            print("Error: ID cannot contain whitespace.")
    description = input("Enter a description of the sequence: ")
    name = input("Enter your name: ")

    sequence = generate_sequence(length)
    sequence_with_name = insert_name(sequence, name)

    fasta_str = format_fasta(seq_id, description, sequence_with_name)
    filename = f"{seq_id}.fasta"
    with open(filename, 'w') as f:
        f.write(fasta_str)
    print(f"Sequence saved to file: {filename}")

    stats = calculate_stats(sequence)
    print(f"\nSequence statistics (n={length}):")
    for base in ('A', 'C', 'G', 'T'):
        print(f"  {base}: {stats[base]:.2f}%")
    print(f"  GC-content: {stats['GC']:.2f}%")

def find_motifs(sequence: str, motif: str) -> list:
    """Searches for all occurrences of a motif in the sequence.
    Returns a list of positions indexed from 1 (biological convention).
    """
    positions = []
    start = 0
    pure_seq = ''.join(ch for ch in sequence if ch.isupper())
    while True:
        pos = pure_seq.find(motif.upper(), start)
        if pos == -1:
            break
        positions.append(pos + 1)
        start = pos + 1
    return positions


def transcribe_to_mrna(sequence: str) -> str:
    """Returns the mRNA sequence by replacing T with U.
    Operates only on uppercase nucleotides, preserving embedded name letters.
    """
    return sequence.replace('T', 'U')


def complement(sequence: str) -> str:
    """Returns the reverse complementary strand of the sequence.
    Lowercase name letters are preserved but not complemented.
    """
    mapping = {'A': 'T', 'T': 'A', 'C': 'G', 'G': 'C'}
    comp = ''.join(mapping.get(ch, ch) for ch in sequence)
    return comp[::-1]


def find_orfs(sequence: str, min_length: int = 30) -> list:
    """Searches for all ORFs (ATG to TAA/TAG/TGA) with a minimum length.
    Returns a list of dicts with keys: start, end, length (1-based positions).
    """
    pure_seq = ''.join(ch for ch in sequence if ch.isupper())
    stop_codons = {'TAA', 'TAG', 'TGA'}
    orfs = []
    for i in range(len(pure_seq) - 2):
        if pure_seq[i:i+3] == 'ATG':
            for j in range(i + 3, len(pure_seq) - 2, 3):
                codon = pure_seq[j:j+3]
                if codon in stop_codons:
                    length = j + 3 - i
                    if length >= min_length:
                        orfs.append({'start': i + 1, 'end': j + 3, 'length': length})
                    break
    return orfs

def main():
    """Orchestrates all features: input, generation, file save, and extras."""
    length = validate_positive_int("Enter sequence length: ")
    seq_id = ""
    while not seq_id or any(ch.isspace() for ch in seq_id):
        seq_id = input("Enter sequence ID: ")
        if any(ch.isspace() for ch in seq_id):
            print("Error: ID cannot contain whitespace.")
    description = input("Enter a description of the sequence: ")
    name = input("Enter your name: ")

    sequence = generate_sequence(length)
    sequence_with_name = insert_name(sequence, name)

    fasta_content = format_fasta(seq_id, description, sequence_with_name)

    rev_comp = complement(sequence)
    fasta_content += format_fasta(seq_id + "_RC", "reverse complement", rev_comp)

    mrna = transcribe_to_mrna(sequence)
    fasta_content += format_fasta(seq_id + "_mRNA", "mRNA transcript", mrna)

    filename = f"{seq_id}.fasta"
    with open(filename, 'w') as f:
        f.write(fasta_content)
    print(f"Sequence saved to file: {filename}")

    stats = calculate_stats(sequence)
    print(f"\nSequence statistics (n={length}):")
    for base in ('A', 'C', 'G', 'T'):
        print(f"  {base}: {stats[base]:.2f}%")
    print(f"  GC-content: {stats['GC']:.2f}%")

    motif = input("\nEnter motif to search (or press Enter to skip): ")
    if motif:
        positions = find_motifs(sequence, motif)
        if positions:
            print(f"Motif '{motif}' found at positions: {positions}")
        else:
            print(f"Motif '{motif}' not found.")

    min_orf = validate_positive_int("Enter minimum ORF length: ", min_val=3, max_val=100_000)
    orfs = find_orfs(sequence, min_orf)
    if orfs:
        print(f"\nORFs found ({len(orfs)}):")
        for orf in orfs:
            print(f"  start={orf['start']}, end={orf['end']}, length={orf['length']}")
    else:
        print("No ORFs found.")


if __name__ == "__main__":
    main()