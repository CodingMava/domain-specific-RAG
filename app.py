# app.py
from fastapi import FastAPI
from pydantic import BaseModel
from model import ResumeSummarizer
import os

app = FastAPI(title="AI Resume Summarizer & Skill Extractor")

class ResumeInput(BaseModel):
    resume_text: str

# Initialize model
API_KEY = os.getenv("OPENAI_API_KEY", "your-api-key-here")
summarizer = ResumeSummarizer(API_KEY)

@app.post("/summarize")
def summarize_resume(req: ResumeInput):
    summary = summarizer.summarize_resume(req.resume_text)
    return {"summary": summary}

@app.post("/extract_skills")
def extract_skills(req: ResumeInput):
    skills = summarizer.extract_skills(req.resume_text)
    return {"skills": skills}
