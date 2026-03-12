"""
Genomic Mutation Report Generator
---------------------------------

Creates a PDF report summarizing:

• Variant statistics
• Gene mutations
• Population PCA
• Mutation density
• AI interpretation

Output:
results/reports/genomic_mutation_report.pdf
"""

import os
import pandas as pd
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
from reportlab.lib.styles import getSampleStyleSheet


VCF_DIR = "results/vcf"
FIGURE_DIR = "results/figures"
REPORT_DIR = "results/reports"

REPORT_FILE = "results/reports/genomic_mutation_report.pdf"


def count_mutations():

    mutation_counts = {}

    for file in os.listdir(VCF_DIR):

        if file.endswith(".vcf"):

            path = os.path.join(VCF_DIR, file)

            df = pd.read_csv(path, comment="#", sep="\t", header=None)

            mutation_counts[file] = len(df)

    return mutation_counts


def create_report():

    os.makedirs(REPORT_DIR, exist_ok=True)

    styles = getSampleStyleSheet()

    elements = []

    elements.append(Paragraph("Genomic Mutation Detection Report", styles['Title']))

    elements.append(Spacer(1,20))

    elements.append(
        Paragraph(
        "Comparative genomic analysis between Bos indicus and Bos taurus.",
        styles['Normal']
        )
    )

    elements.append(Spacer(1,20))


    # Mutation statistics
    elements.append(Paragraph("Mutation Statistics", styles['Heading2']))

    mutation_counts = count_mutations()

    for sample, count in mutation_counts.items():

        text = f"{sample} : {count} detected variants"

        elements.append(Paragraph(text, styles['Normal']))

        elements.append(Spacer(1,10))


    # Add mutation density figure
    density_plot = os.path.join(FIGURE_DIR, "mutation_density.png")

    if os.path.exists(density_plot):

        elements.append(Spacer(1,20))

        elements.append(Paragraph("Mutation Density Plot", styles['Heading2']))

        elements.append(Image(density_plot, width=400, height=300))


    # Add PCA figure if exists
    pca_plot = os.path.join(FIGURE_DIR, "pca_plot.png")

    if os.path.exists(pca_plot):

        elements.append(Spacer(1,20))

        elements.append(Paragraph("Population PCA", styles['Heading2']))

        elements.append(Image(pca_plot, width=400, height=300))


    doc = SimpleDocTemplate(REPORT_FILE)

    doc.build(elements)

    print("\nReport generated:", REPORT_FILE)


if __name__ == "__main__":

    create_report()