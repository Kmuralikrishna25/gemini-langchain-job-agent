# searching the job popstings using google gemini in linkedin

import os
import requests
from dotenv import load_dotenv

load_dotenv()
JOB_API_KEY = os.getenv("JOB_API_KEY")

def fetch_jobs(query="machine learning engineer", location="india"):
    url = "https://jsearch.p.rapidapi.com/search"
    headers = {
        "X-RapidAPI-Key": JOB_API_KEY,
        "X-RapidAPI-Host": "jsearch.p.rapidapi.com"
    }
    params = {
        "query": f"{query} in {location}",
        "page": 1,
        "num_pages": 1
    }

    response = requests.get(url, headers=headers, params=params)
    data = response.json()

    jobs = []
    for job in data.get("data", []):
        jobs.append({
            "title": job.get("job_title"),
            "company": job.get("employer_name"),
            "description": job.get("job_description"),
            "apply_link": job.get("job_apply_link")
        })
    return jobs
