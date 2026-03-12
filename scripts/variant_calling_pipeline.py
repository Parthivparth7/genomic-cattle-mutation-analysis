"""
Variant Calling Pipeline
========================

Runs:

1. GATK HaplotypeCaller
2. Variant Filtering

Input:
results/bam/

Output:
results/vcf/
"""

import os
import subprocess


REFERENCE = "data/reference/bos_genome.fa"
BAM_DIR = "results/bam"
VCF_DIR = "results/vcf"


def run(cmd):

    print("\nRunning:", cmd)

    subprocess.run(cmd, shell=True, check=True)


def call_variants():

    os.makedirs(VCF_DIR, exist_ok=True)

    for file in os.listdir(BAM_DIR):

        if file.endswith("_sorted.bam"):

            bam_path = os.path.join(BAM_DIR, file)

            sample = file.replace("_sorted.bam", "")

            raw_vcf = os.path.join(VCF_DIR, sample + ".vcf")

            filtered_vcf = os.path.join(VCF_DIR, sample + "_filtered.vcf")

            run(f"""
gatk HaplotypeCaller \
-R {REFERENCE} \
-I {bam_path} \
-O {raw_vcf}
""")

            run(f"""
gatk VariantFiltration \
-R {REFERENCE} \
-V {raw_vcf} \
-O {filtered_vcf} \
--filter-expression "QD < 2.0 || FS > 60.0" \
--filter-name "basic_filter"
""")


def main():

    print("\nStarting Variant Calling Pipeline")

    call_variants()

    print("\nVariant calling completed")


if __name__ == "__main__":

    main()