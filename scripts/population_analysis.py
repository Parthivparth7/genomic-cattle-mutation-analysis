"""
Population Genetics Analysis
"""

import subprocess
import os


VCF_DIR = "results/vcf"
OUTPUT_DIR = "results/population"


def run(cmd):

    print("Running:", cmd)

    subprocess.run(cmd, shell=True, check=True)


def plink_analysis():

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    for file in os.listdir(VCF_DIR):

        if file.endswith(".vcf"):

            vcf = os.path.join(VCF_DIR, file)

            prefix = file.replace(".vcf", "")

            run(f"""
plink --vcf {vcf} \
--make-bed \
--out {OUTPUT_DIR}/{prefix}
""")

            run(f"""
plink --bfile {OUTPUT_DIR}/{prefix} \
--pca \
--out {OUTPUT_DIR}/{prefix}_pca
""")


if __name__ == "__main__":

    plink_analysis()