from fastapi import FastAPI, UploadFile, File, Form
from resume_parser import extract_text
from model import calculate_score
import shutil

app = FastAPI()

@app.post("/analyze")

async def analyze_resume(
    resume: UploadFile = File(...),
    job_description: str = Form(...)
):

    file_path = f"uploads/{resume.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(
            resume.file,
            buffer
        )

    resume_text = extract_text(file_path)

    score = calculate_score(
        resume_text,
        job_description
    )

    return {
        "ATS Score": score
    }