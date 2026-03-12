"""
Agentic Genomic Pipeline
"""

from langgraph.graph import StateGraph


def qc_step(state):

    print("Running FASTQ QC")

    return state


def alignment_step(state):

    print("Running BWA alignment")

    return state


def variant_step(state):

    print("Running GATK variant calling")

    return state


def mutation_model(state):

    print("Running DNABERT mutation detection")

    return state


builder = StateGraph()

builder.add_node("qc", qc_step)
builder.add_node("alignment", alignment_step)
builder.add_node("variant", variant_step)
builder.add_node("mutation_model", mutation_model)

builder.set_entry_point("qc")

builder.add_edge("qc", "alignment")
builder.add_edge("alignment", "variant")
builder.add_edge("variant", "mutation_model")

pipeline = builder.compile()


if __name__ == "__main__":

    pipeline.invoke({})