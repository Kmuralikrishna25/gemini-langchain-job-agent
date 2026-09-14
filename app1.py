# app.py
import streamlit as st
from agents.job_search import fetch_jobs
from agents.job_filter import filter_jobs
from agents.resume_matcher import rank_jobs
from agents.cover_letter import generate_cover_letter
from agents.tracker import save_application
from tools.resume_loader import load_resume

st.set_page_config(page_title="Job Application Agent", layout="wide")
st.title("🤖 Automated Job Application Agent")

# 1️⃣ Load resume automatically
st.header("Step 1: Loading Resume")
resume_path = r"C:\Users\Muralikrishna\Downloads\Murali_Krishna_Data_Scientist_resume 2.pdf"
resume_docs = load_resume(resume_path)

if not resume_docs:
    st.error("⚠️ Failed to load the resume. Exiting.")
else:
    st.success("✅ Resume loaded successfully!")

    # 2️⃣ Fetch jobs
    st.header("Step 2: Fetching Jobs")
    jobs = fetch_jobs()
    if not jobs:
        st.warning("⚠️ No jobs fetched.")
    else:
        st.success(f"Fetched {len(jobs)} jobs.")

        # 3️⃣ Filter jobs
        st.header("Step 3: Filtering Jobs")
        jobs = filter_jobs(jobs)
        if not jobs:
            st.warning("⚠️ No jobs after filtering.")
        else:
            st.success(f"{len(jobs)} jobs after filtering.")

            # 4️⃣ Safely extract file paths
            job_paths = []
            valid_jobs = []
            for idx, job in enumerate(jobs, start=1):
                if isinstance(job, dict) and 'file_path' in job:
                    job_paths.append(job['file_path'])
                    valid_jobs.append(job)
                else:
                    st.warning(f"Skipping job at index {idx}: missing 'file_path' -> {job}")

            if not job_paths:
                st.warning("⚠️ No valid job paths to match.")
            else:
                # 5️⃣ Match Resume
                st.header("Step 4: Matching Resume with Jobs")
                ranked_jobs = rank_jobs(resume_docs, job_paths)
                if not ranked_jobs:
                    st.warning("⚠️ No jobs matched your resume.")
                else:
                    st.success(f"Found {len(ranked_jobs)} matched jobs!")

                    # 6️⃣ Display Top Matched Jobs & Generate Cover Letters
                    st.header("Step 5: Top Matched Jobs")
                    for job_path, score in ranked_jobs[:5]:
                        job = next((j for j in valid_jobs if j['file_path'] == job_path), None)
                        if not job:
                            continue

                        st.subheader(f"{job.get('title', 'N/A')} at {job.get('company', 'N/A')}")
                        st.write(f"**Match Score:** {score:.2f}")
                        st.write(f"**Apply Link:** {job.get('apply_link', 'N/A')}")

                        # Generate Cover Letter
                        resume_text = " ".join([doc.page_content for doc in resume_docs])
                        cover_letter = generate_cover_letter(job, resume_text)
                        st.text_area("Generated Cover Letter", cover_letter, height=250)

                        # Save Application
                        save_application(job, score)
                        st.success("Application saved.")

st.markdown("---")
st.write("Powered by your Automated Job Application Agent 🤖")
