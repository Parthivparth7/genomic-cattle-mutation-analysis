Write-Host "====================================="
Write-Host "Genomic AI Project Environment Setup"
Write-Host "====================================="

# -------------------------
# STEP 1 : Create Conda Environment
# -------------------------

Write-Host "Creating Conda Environment..."

conda create -n genomics-ai python=3.10 -y

conda activate genomics-ai

# -------------------------
# STEP 2 : Configure Conda Channels
# -------------------------

Write-Host "Configuring Bioconda Channels..."

conda config --add channels defaults
conda config --add channels bioconda
conda config --add channels conda-forge
conda config --set channel_priority strict

# -------------------------
# STEP 3 : Install Genomics Tools
# -------------------------

Write-Host "Installing Bioinformatics Tools..."

conda install fastqc -y
conda install trimmomatic -y
conda install bwa -y
conda install samtools -y
conda install gatk4 -y
conda install snpeff -y
conda install plink -y
conda install vcftools -y
conda install sra-tools -y

# -------------------------
# STEP 4 : Install Python Libraries
# -------------------------

Write-Host "Installing Python Libraries..."

pip install pandas
pip install numpy
pip install matplotlib
pip install seaborn
pip install scikit-learn
pip install biopython
pip install fastapi
pip install uvicorn
pip install pydantic

# Save dependencies
pip freeze > requirements.txt

# -------------------------
# STEP 5 : Configure Git
# -------------------------

Write-Host "Initializing Git Repository..."

git init
git add .
git commit -m "Initial commit: Genomic Mutation Detection Platform"

# -------------------------
# STEP 6 : Create Dockerfile
# -------------------------

Write-Host "Creating Dockerfile..."

$dockerfile = @"
FROM python:3.10

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["uvicorn", "api.fastapi_genomic_service:app", "--host", "0.0.0.0", "--port", "8000"]
"@

$dockerfile | Out-File -FilePath docker/Dockerfile -Encoding utf8

Write-Host "Dockerfile created."

# -------------------------
# STEP 7 : Verify Tools
# -------------------------

Write-Host "Verifying Installation..."

fastqc --version
samtools --version
bwa
gatk --version

Write-Host "====================================="
Write-Host "Setup Completed Successfully"
Write-Host "====================================="