import sqlite3

DB_PATH = "data/applications.db"

def save_application(job, score):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS applications(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        company TEXT,
        score REAL,
        apply_link TEXT
    )
    """)

    cursor.execute("""
    INSERT INTO applications(title, company, score, apply_link)
    VALUES (?, ?, ?, ?)
    """, (job["title"], job["company"], score, job["apply_link"]))

    conn.commit()
    conn.close()
