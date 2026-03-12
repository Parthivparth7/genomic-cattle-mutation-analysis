"""
Mutation Interpretation Agent
-----------------------------

Uses a local LLM (Ollama) to explain
biological significance of detected mutations.
"""

import subprocess


def interpret_mutation(gene):

    prompt = f"""
Explain the biological significance of mutation in gene {gene}
in cattle genome. Discuss effects on milk production,
heat tolerance, and immune response.
"""

    cmd = f'ollama run llama3 "{prompt}"'

    subprocess.run(cmd, shell=True)


if __name__ == "__main__":

    genes = ["TLR4", "DGAT1", "PRL", "CSN2", "HSP70"]

    for gene in genes:

        print("\nAnalyzing mutation for:", gene)

        interpret_mutation(gene)