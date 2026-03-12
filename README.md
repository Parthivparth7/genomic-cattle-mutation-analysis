User uploads FASTQ
        │
        ▼
Agent Controller (LangGraph)
        │
 ┌──────┼──────────────┐
 │      │              │
 ▼      ▼              ▼

QC Agent      Alignment Agent     Variant Agent
(FastQC)      (BWA)               (GATK)

        │
        ▼
Mutation AI Agent
(DNABERT Model)

        │
        ▼
Genomic Interpretation Agent
(Ollama LLaMA)

        │
        ▼
Streaming Results → FastAPI

                FastAPI Server
                       │
                       ▼
              Agentic AI Controller
                       │
    ┌───────────────┬───────────────┬───────────────┐
    ▼               ▼               ▼

Data Agent      Bioinformatics Agent      AI Model Agent
Download SRA    QC / Alignment / GATK     DNABERT

                       │
                       ▼

                LLM Interpretation
                       │
                       ▼

               Mutation Research Report

genomic-cattle-mutation-analysis

agents/
   genomic_research_agent.py
   mutation_interpretation_agent.py

api/
   fastapi_genomic_service.py

models/
   dnabert_gpu_model.py

scripts/
   download_sra.py
   qc_pipeline.py
   alignment_pipeline.py
   variant_calling_pipeline.py
   population_analysis.py
   mutation_visualization.py
   train_dnabert_model.py

data/
results/

run_genomic_pipeline.py