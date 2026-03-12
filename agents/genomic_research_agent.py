"""
Agentic Genomic Research Pipeline
---------------------------------

Autonomous AI agent that runs the entire
genomic mutation detection pipeline.

Pipeline stages:
1. Download SRA data
2. Quality Control
3. Alignment
4. Variant Calling
5. Population Analysis
6. DNABERT Mutation Model
"""

import subprocess
from langgraph.graph import StateGraph


# -------------------------------
# Pipeline Steps
# -------------------------------

def download_data(state):

    print("\n[AI AGENT] Downloading genomic dataset")

    subprocess.run("python scripts/download_sra.py", shell=True)

    return state


def run_qc(state):

    print("\n[AI AGENT] Running QC pipeline")

    subprocess.run("python scripts/qc_pipeline.py", shell=True)

    return state


def run_alignment(state):

    print("\n[AI AGENT] Running genome alignment")

    subprocess.run("python scripts/alignment_pipeline.py", shell=True)

    return state


def run_variant_calling(state):

    print("\n[AI AGENT] Running variant detection")

    subprocess.run("python scripts/variant_calling_pipeline.py", shell=True)

    return state


def run_population_analysis(state):

    print("\n[AI AGENT] Running population genetics")

    subprocess.run("python scripts/population_analysis.py", shell=True)

    return state


def run_mutation_model(state):

    print("\n[AI AGENT] Running DNABERT mutation model")

    subprocess.run("python scripts/train_dnabert_model.py", shell=True)

    return state


# -------------------------------
# LangGraph Agent Workflow
# -------------------------------

builder = StateGraph()

builder.add_node("download", download_data)
builder.add_node("qc", run_qc)
builder.add_node("alignment", run_alignment)
builder.add_node("variant", run_variant_calling)
builder.add_node("population", run_population_analysis)
builder.add_node("mutation_model", run_mutation_model)

builder.set_entry_point("download")

builder.add_edge("download", "qc")
builder.add_edge("qc", "alignment")
builder.add_edge("alignment", "variant")
builder.add_edge("variant", "population")
builder.add_edge("population", "mutation_model")

pipeline = builder.compile()


# -------------------------------
# Run Agent
# -------------------------------

if __name__ == "__main__":

    print("\n===== AGENTIC GENOMIC PIPELINE STARTED =====\n")

    pipeline.invoke({})

    print("\n===== PIPELINE COMPLETED =====")