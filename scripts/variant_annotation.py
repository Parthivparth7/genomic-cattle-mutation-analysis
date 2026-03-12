"""
Variant Annotation Pipeline
---------------------------

Annotates VCF variants using SnpEff.

Input:
results/vcf/

Output:
results/annotated/
"""

import os
import subprocess


VCF_DIR = "results/vcf"
ANNOT_DIR = "results/annotated"


def run(cmd):

    print("\nRunning:", cmd)

    subprocess.run(cmd, shell=True, check=True)


def annotate_variants():

    os.makedirs(ANNOT_DIR, exist_ok=True)

    for file in os.listdir(VCF_DIR):

        if file.endswith(".vcf"):

            vcf_path = os.path.join(VCF_DIR, file)

            output = os.path.join(ANNOT_DIR, file.replace(".vcf", "_annotated.vcf"))

            cmd = f"""
snpEff Bos_taurus \
{vcf_path} > {output}
"""

            run(cmd)


if __name__ == "__main__":

    annotate_variants()