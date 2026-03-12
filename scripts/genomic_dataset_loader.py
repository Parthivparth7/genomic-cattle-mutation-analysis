"""
Genomic Dataset Loader
----------------------

Reads FASTQ files and converts DNA sequences into
k-mer encoded tensors for the DNABERT mutation model.

Input directory:
data/raw_fastq/

Output:
PyTorch Dataset
"""

import os
import torch
from torch.utils.data import Dataset
from Bio import SeqIO

from scripts.kmer_encoding import encode_sequence


class GenomicDataset(Dataset):

    def __init__(self, fastq_dir, label, k=6, max_length=200):

        self.fastq_dir = fastq_dir
        self.label = label
        self.k = k
        self.max_length = max_length

        self.sequences = []

        for file in os.listdir(fastq_dir):

            if file.endswith(".fastq") or file.endswith(".fq"):

                path = os.path.join(fastq_dir, file)

                for record in SeqIO.parse(path, "fastq"):

                    seq = str(record.seq)

                    self.sequences.append(seq)

        print("Loaded sequences:", len(self.sequences))

    def __len__(self):

        return len(self.sequences)

    def __getitem__(self, idx):

        sequence = self.sequences[idx]

        tokens = encode_sequence(sequence, k=self.k)

        if len(tokens) > self.max_length:

            tokens = tokens[:self.max_length]

        else:

            padding = self.max_length - len(tokens)

            tokens = list(tokens) + [0] * padding

        tokens = torch.tensor(tokens, dtype=torch.long)

        label = torch.tensor(self.label, dtype=torch.long)

        return tokens, label


# -------------------------------------------------
# Example usage
# -------------------------------------------------

if __name__ == "__main__":

    dataset = GenomicDataset(
        fastq_dir="data/raw_fastq/",
        label=0
    )

    print("Dataset size:", len(dataset))

    sample = dataset[0]

    print("Sample tokens shape:", sample[0].shape)