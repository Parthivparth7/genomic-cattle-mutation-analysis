"""
Mutation Visualization
"""

import pandas as pd
import matplotlib.pyplot as plt


VCF_FILE = "results/vcf/sample_filtered.vcf"


def load_vcf():

    df = pd.read_csv(
        VCF_FILE,
        comment="#",
        sep="\t",
        header=None
    )

    df.columns = [
        "chr","pos","id","ref","alt","qual",
        "filter","info"
    ]

    return df


def mutation_density(df):

    plt.hist(df["pos"], bins=100)

    plt.title("Mutation Density")

    plt.xlabel("Genome Position")

    plt.ylabel("Mutation Count")

    plt.savefig("results/figures/mutation_density.png")

    plt.show()


if __name__ == "__main__":

    df = load_vcf()

    mutation_density(df)