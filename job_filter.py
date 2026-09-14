#Filtering out duplicate job postings and those without descriptions


def filter_jobs(jobs):
    unique_jobs = []
    seen = set()

    for job in jobs:
        key = (job["title"], job["company"])
        if key not in seen and job["description"]:
            unique_jobs.append(job)
            seen.add(key)

    return unique_jobs
