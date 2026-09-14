# Matching resumes to job descriptions using sentence embeddings and Gemini

# agents/resume_matcher.py

from tools.similarity import cosine_similarity
from tools.resume_loader import load_resume

def rank_jobs(resume_docs, job_paths):
    """
    Rank multiple job descriptions against a single resume.

    :param resume_docs: List[Document] (already loaded resume)
    :param job_paths: List[str] paths to job description files
    :return: List of tuples (job_path, similarity_score) sorted by best match
    """
    results = []

    for job_path in job_paths:
        job_docs = load_resume(job_path)
        score = cosine_similarity(resume_docs, job_docs)
        results.append((job_path, score))

    # Sort by highest similarity score
    results.sort(key=lambda x: x[1], reverse=True)
    return results

