"""
Automatic Genomic Research Paper Generator
"""

import os
import pandas as pd
import pypandoc


VCF_DIR = "results/vcf"
FIGURE_DIR = "results/figures"
OUTPUT_FILE = "results/paper/genomic_mutation_study.md"


def mutation_summary():

    summary = []

    for file in os.listdir(VCF_DIR):

        if file.endswith(".vcf"):

            path = os.path.join(VCF_DIR, file)

            df = pd.read_csv(path, comment="#", sep="\t", header=None)

            count = len(df)

            summary.append((file, count))

    return summary


def generate_paper():

    summary = mutation_summary()

    with open(OUTPUT_FILE, "w") as f:

        f.write("# Comparative Genomic Mutation Analysis\n\n")

        f.write("## Abstract\n")

        f.write(
        "This study compares genomic mutations between Bos indicus "
        "and Bos taurus cattle using a bioinformatics pipeline "
        "and deep learning mutation detection model.\n\n"
        )

        f.write("## Introduction\n")

        f.write(
        "Cattle genomics plays an important role in understanding "
        "traits such as milk production, disease resistance, and "
        "heat tolerance.\n\n"
        )

        f.write("## Methods\n")

        f.write(
        "The pipeline includes FASTQ quality control, genome alignment, "
        "variant calling, population genetics analysis, and a DNABERT "
        "deep learning model for mutation detection.\n\n"
        )

        f.write("## Results\n")

        for sample, count in summary:

            f.write(f"- {sample} : {count} detected variants\n")

        f.write("\n")

        f.write("## Figures\n")

        if os.path.exists(FIGURE_DIR):

            for fig in os.listdir(FIGURE_DIR):

                f.write(f"![{fig}]({FIGURE_DIR}/{fig})\n")

        f.write("\n")

        f.write("## Discussion\n")

        f.write(
        "Detected mutations may influence important cattle genes "
        "associated with milk yield, immune response, and adaptation "
        "to environmental stress.\n"
        )


if __name__ == "__main__":

    generate_paper()

    print("\nResearch paper generated:", OUTPUT_FILE)

pypandoc.convert_file(
    "results/paper/genomic_mutation_study.md",
    "pdf",
    outputfile="results/paper/genomic_mutation_study.pdf"
)
