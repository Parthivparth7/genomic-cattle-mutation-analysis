from scripts.pipeline_progress import update_progress
import subprocess


def run(cmd):
    subprocess.run(cmd, shell=True, check=True)


def main():

    update_progress("download_sra", "running")
    run("python scripts/download_sra.py")

    update_progress("qc_pipeline", "running")
    run("python scripts/qc_pipeline.py")

    update_progress("alignment", "running")
    run("python scripts/alignment_pipeline.py")

    update_progress("variant_calling", "running")
    run("python scripts/variant_calling_pipeline.py")
    run("python scripts/variant_annotation.py")

    update_progress("mutation_model", "running")
    run("python scripts/train_dnabert_model.py")
    run("python scripts/gene_mutation_analysis.py")

    update_progress("pipeline", "completed")


if __name__ == "__main__":
    main()