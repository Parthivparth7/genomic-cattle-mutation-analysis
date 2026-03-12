"""
k-mer Encoding Script
---------------------

Converts DNA sequences into k-mer tokens for DNABERT.

Example:
ATGCGATCGT

k=6

ATGCGA
TGCGAT
GCGATC
CGATCG
GATCGT
"""

import itertools
import numpy as np


# -------------------------------------------------
# Generate k-mer vocabulary
# -------------------------------------------------

def generate_kmer_vocab(k=6):

    bases = ["A", "T", "G", "C"]

    kmers = ["".join(p) for p in itertools.product(bases, repeat=k)]

    vocab = {kmer: idx for idx, kmer in enumerate(kmers)}

    return vocab


# -------------------------------------------------
# Convert sequence → k-mer tokens
# -------------------------------------------------

def sequence_to_kmers(sequence, k=6):

    sequence = sequence.upper()

    kmers = []

    for i in range(len(sequence) - k + 1):

        kmer = sequence[i:i+k]

        if "N" not in kmer:

            kmers.append(kmer)

    return kmers


# -------------------------------------------------
# Encode k-mers to token IDs
# -------------------------------------------------

def encode_kmers(kmers, vocab):

    tokens = []

    for kmer in kmers:

        token_id = vocab.get(kmer, None)

        if token_id is not None:

            tokens.append(token_id)

    return np.array(tokens)


# -------------------------------------------------
# Full pipeline
# -------------------------------------------------

def encode_sequence(sequence, k=6):

    vocab = generate_kmer_vocab(k)

    kmers = sequence_to_kmers(sequence, k)

    tokens = encode_kmers(kmers, vocab)

    return tokens


# -------------------------------------------------
# Example run
# -------------------------------------------------

if __name__ == "__main__":

    dna_sequence = "ATGCGATCGTAGCTAGCTAG"

    print("DNA sequence:", dna_sequence)

    tokens = encode_sequence(dna_sequence, k=6)

    print("Encoded tokens:")

    print(tokens)