"""
Genome Alignment Pipeline
=========================

Runs:

1. BWA alignment
2. SAMtools conversion
3. SAMtools sorting
4. BAM indexing

Input:
data/processed/

Output:
results/bam/
"""

import os
import subprocess


FASTQ_DIR = "data/processed"
REFERENCE = "data/reference/bos_genome.fa"
OUTPUT_DIR = "results/bam"


def run(cmd):

    print("\nRunning:", cmd)

    subprocess.run(cmd, shell=True, check=True)


def bwa_index():

    print("\nIndexing reference genome")

    run(f"bwa index {REFERENCE}")


def align_reads():

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    for file in os.listdir(FASTQ_DIR):

        if file.endswith("_1_trimmed.fastq"):

            r1 = os.path.join(FASTQ_DIR, file)

            r2 = r1.replace("_1_trimmed.fastq", "_2_trimmed.fastq")

            sample = file.replace("_1_trimmed.fastq", "")

            sam = os.path.join(OUTPUT_DIR, sample + ".sam")

            bam = os.path.join(OUTPUT_DIR, sample + ".bam")

            sorted_bam = os.path.join(OUTPUT_DIR, sample + "_sorted.bam")

            run(f"bwa mem {REFERENCE} {r1} {r2} > {sam}")

            run(f"samtools view -Sb {sam} > {bam}")

            run(f"samtools sort {bam} -o {sorted_bam}")

            run(f"samtools index {sorted_bam}")


def main():

    print("\nStarting Alignment Pipeline")

    bwa_index()

    align_reads()

    print("\nAlignment completed")


if __name__ == "__main__":

    main()