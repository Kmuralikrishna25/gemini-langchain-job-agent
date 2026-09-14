from agents.job_search import fetch_jobs
from agents.job_filter import filter_jobs
from agents.resume_matcher import rank_jobs
from agents.cover_letter import generate_cover_letter
from agents.tracker import save_application
from tools.resume_loader import load_resume

def run_pipeline():
    # 1️⃣ Load resume once
    print("Loading resume...")
    resume_path = r"C:\Users\Muralikrishna\Downloads\Murali_Krishna_Data_Scientist_resume 2.pdf"
    resume_docs = load_resume(resume_path)
    if not resume_docs:
        print("⚠️ Resume could not be loaded. Exiting pipeline.")
        return

    # 2️⃣ Fetch jobs
    print("Fetching real jobs...")
    jobs = fetch_jobs()  # returns list of job dicts
    if not jobs:
        print("⚠️ No jobs fetched. Exiting pipeline.")
        return

    # 3️⃣ Filter jobs
    print("Filtering jobs...")
    jobs = filter_jobs(jobs)
    if not jobs:
        print("⚠️ No jobs after filtering. Exiting pipeline.")
        return

    # 4️⃣ Safely extract job file paths
    job_paths = []
    valid_jobs = []
    for idx, job in enumerate(jobs, start=1):
        if isinstance(job, dict) and 'file_path' in job:
            job_paths.append(job['file_path'])
            valid_jobs.append(job)
        else:
            print(f"⚠️ Skipping job at index {idx}: missing 'file_path' -> {job}")

    if not job_paths:
        print("⚠️ No valid job paths found. Exiting pipeline.")
        return

    # 5️⃣ Match resume with jobs
    print("Matching resume with jobs...")
    ranked_jobs = rank_jobs(resume_docs, job_paths)
    if not ranked_jobs:
        print("⚠️ No ranked jobs found. Exiting pipeline.")
        return

    # 6️⃣ Display top jobs and generate cover letters
    print("\nTop Matched Jobs:\n")
    for job_path, score in ranked_jobs[:5]:
        # Find the corresponding job dict
        job = next((j for j in valid_jobs if j['file_path'] == job_path), None)
        if not job:
            print(f"⚠️ No job info found for file path: {job_path}")
            continue

        print("=" * 60)
        print(f"Title: {job.get('title', 'N/A')}")
        print(f"Company: {job.get('company', 'N/A')}")
        print(f"Match Score: {score:.2f}")
        print(f"Apply Link: {job.get('apply_link', 'N/A')}")

        # 7️⃣ Generate cover letter
        print("\nGenerating Cover Letter...\n")
        resume_text = " ".join([doc.page_content for doc in resume_docs])
        cover_letter = generate_cover_letter(job, resume_text)
        print(cover_letter)

        # 8️⃣ Save application
        save_application(job, score)

    print("\nPipeline completed successfully!")
