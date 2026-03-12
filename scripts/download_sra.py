"""
NCBI SRA Downloader
===================

Downloads genomic FASTQ data for:

Bos indicus
Bos taurus (Holstein-Friesian)

Data Source:
NCBI SRA

Output directory:
data/raw_fastq/
"""

import os
import subprocess
import pandas as pd


# ----------------------------------
# SRA Project IDs
# ----------------------------------

PROJECTS = {
    "indicus": "PRJNA432857",
    "taurus": "PRJNA210937"
}

BASE_DIR = "data/raw_fastq"


def run(cmd):

    print("\nRunning command:")
    print(cmd)

    subprocess.run(cmd, shell=True, check=True)


def get_runs(accession):

    print("\nFetching run metadata:", accession)

    runinfo = "runinfo.csv"

    cmd = f'esearch -db sra -query {accession} | efetch -format runinfo > {runinfo}'
    run(cmd)

    df = pd.read_csv(runinfo)

    runs = df["Run"].tolist()

    return runs


def download_runs(runs, outdir, limit=3):

    os.makedirs(outdir, exist_ok=True)

    os.chdir(outdir)

    runs = runs[:limit]

    print("\nDownloading runs:", runs)

    for run in runs:

        run(f"prefetch {run}")

        run(f"fasterq-dump {run} --split-files")

    os.chdir("../../..")


def main():

    os.makedirs(BASE_DIR, exist_ok=True)

    for name, accession in PROJECTS.items():

        print("\nProcessing project:", name)

        runs = get_runs(accession)

        project_dir = os.path.join(BASE_DIR, name)

        download_runs(runs, project_dir)


if __name__ == "__main__":

    main()