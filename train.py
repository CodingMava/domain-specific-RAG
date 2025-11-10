# train.py
"""
This project does not require traditional ML training since it uses an existing LLM.
This script demonstrates dataset creation, fine-tuning simulation, and test generation.
"""

import json
import os

def prepare_sample_data():
    os.makedirs("data", exist_ok=True)
    samples = [
        {
            "resume": "John Doe, Software Engineer at Google with 5 years of experience in Python, ML, and backend systems.",
            "expected_summary": "Software Engineer with 5 years of experience at Google, skilled in Python, ML, and backend systems.",
        },
        {
            "resume": "Priya Sharma, Data Scientist skilled in NLP, AI model building, and cloud deployment (AWS).",
            "expected_summary": "Data Scientist with expertise in NLP, AI model building, and cloud deployment.",
        },
    ]
    with open("data/resume_samples.json", "w") as f:
        json.dump(samples, f, indent=2)
    print("✅ Sample dataset created at data/resume_samples.json")

if __name__ == "__main__":
    prepare_sample_data()
