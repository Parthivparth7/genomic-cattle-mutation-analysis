"""
FastAPI Genomic Mutation Detection API
"""

from fastapi import FastAPI, UploadFile
import shutil
import subprocess


app = FastAPI()

UPLOAD_DIR = "data/uploads"


@app.post("/upload_fastq")

async def upload_fastq(file: UploadFile):

    path = f"{UPLOAD_DIR}/{file.filename}"

    with open(path, "wb") as buffer:

        shutil.copyfileobj(file.file, buffer)

    return {"status": "file uploaded", "file": file.filename}


@app.post("/run_pipeline")

def run_pipeline():

    subprocess.run("python run_genomic_pipeline.py", shell=True)

    return {"status": "pipeline started"}