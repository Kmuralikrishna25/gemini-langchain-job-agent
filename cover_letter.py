import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
model = genai.GenerativeModel("gemini-pro")

def generate_cover_letter(job, resume):
    prompt = f"""
    Write a professional and concise cover letter.

    Job Title: {job['title']}
    Company: {job['company']}

    Job Description:
    {job['description']}

    Candidate Resume:
    {resume}
    """

    response = model.generate_content(prompt)
    return response.text
