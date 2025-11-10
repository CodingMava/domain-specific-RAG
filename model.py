# model.py
import openai

class ResumeSummarizer:
    def __init__(self, api_key: str):
        openai.api_key = api_key

    def summarize_resume(self, resume_text: str):
        prompt = f"""
        You are an AI HR assistant. Summarize this resume in 5 lines focusing on role, key skills, and experience:
        ---
        {resume_text}
        ---
        """
        response = openai.ChatCompletion.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=300
        )
        return response.choices[0].message["content"].strip()

    def extract_skills(self, resume_text: str):
        prompt = f"""
        Extract key technical and soft skills from this resume as a JSON list:
        ---
        {resume_text}
        ---
        Example output: ["Python", "Leadership", "Machine Learning", "Communication"]
        """
        response = openai.ChatCompletion.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=200
        )
        return response.choices[0].message["content"].strip()
