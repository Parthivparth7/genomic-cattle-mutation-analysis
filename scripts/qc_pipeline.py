"""
FASTQ Quality Control Pipeline
==============================

Runs:

1. FastQC
2. Trimmomatic

Input:
data/raw_fastq/

Output:
results/qc_reports/
data/processed/
"""

import os
import subprocess


RAW_DIR = "data/raw_fastq"
QC_DIR = "results/qc_reports"
PROCESSED_DIR = "data/processed"


def run(cmd):

    print("\nRunning:", cmd)

    subprocess.run(cmd, shell=True, check=True)


def fastqc_step():

    os.makedirs(QC_DIR, exist_ok=True)

    for root, dirs, files in os.walk(RAW_DIR):

        for file in files:

            if file.endswith(".fastq") or file.endswith(".fq"):

                path = os.path.join(root, file)

                run(f"fastqc {path} -o {QC_DIR}")


def trimming_step():

    os.makedirs(PROCESSED_DIR, exist_ok=True)

    for root, dirs, files in os.walk(RAW_DIR):

        for file in files:

            if file.endswith("_1.fastq"):

                r1 = os.path.join(root, file)

                r2 = r1.replace("_1.fastq", "_2.fastq")

                out1 = os.path.join(PROCESSED_DIR, file.replace(".fastq", "_trimmed.fastq"))

                out2 = os.path.join(PROCESSED_DIR, file.replace("_1.fastq", "_2_trimmed.fastq"))

                cmd = f"""
trimmomatic PE \
{r1} {r2} \
{out1} /dev/null \
{out2} /dev/null \
SLIDINGWINDOW:4:20 MINLEN:50
"""

                run(cmd)


def main():

    print("\nRunning FASTQ Quality Control Pipeline")

    fastqc_step()

    trimming_step()

    print("\nQC Pipeline Completed")


if __name__ == "__main__":

    main()