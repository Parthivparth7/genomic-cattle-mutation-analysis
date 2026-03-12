"""
Gene Mutation Analysis
Extracts mutations affecting key cattle genes
"""

import pandas as pd


ANNOTATED_VCF = "results/annotated/sample_annotated.vcf"

TARGET_GENES = ["DGAT1","TLR4","PRL","CSN2","HSP70"]


def analyze():

    df = pd.read_csv(
        ANNOTATED_VCF,
        comment="#",
        sep="\t",
        header=None
    )

    df.columns = [
        "chr","pos","id","ref","alt",
        "qual","filter","info"
    ]

    results = []

    for gene in TARGET_GENES:

        matches = df[df["info"].str.contains(gene, na=False)]

        if len(matches) > 0:

            results.append((gene, len(matches)))

    print("\nDetected Gene Mutations")

    for gene, count in results:

        print(gene, ":", count)


if __name__ == "__main__":

    analyze()