Write-Host "Creating Genomic Mutation Analysis Project Structure..."

# Root directories
$dirs = @(
"api",
"data",
"data/raw_fastq",
"data/processed",
"docker",
"models",
"notebooks",
"results",
"results/figures",
"results/tables",
"results/vcf",
"scripts"
)

foreach ($dir in $dirs) {
    New-Item -ItemType Directory -Path $dir -Force
}

# Root files
$files = @(
"README.md",
"requirements.txt",
".gitignore"
)

foreach ($file in $files) {
    New-Item -ItemType File -Path $file -Force
}

# Script files
$script_files = @(
"scripts/download_sra.py",
"scripts/qc_pipeline.py",
"scripts/alignment_pipeline.py",
"scripts/variant_calling_pipeline.py",
"scripts/population_analysis.py"
)

foreach ($file in $script_files) {
    New-Item -ItemType File -Path $file -Force
}

# Model files
$model_files = @(
"models/cnn_lstm_mutation_model.py",
"models/variant_classifier.py"
)

foreach ($file in $model_files) {
    New-Item -ItemType File -Path $file -Force
}

# API file
New-Item -ItemType File -Path "api/fastapi_genomic_service.py" -Force

# Notebook
New-Item -ItemType File -Path "notebooks/mutation_analysis.ipynb" -Force

# Docker file
New-Item -ItemType File -Path "docker/Dockerfile" -Force

Write-Host "Project structure created successfully!"