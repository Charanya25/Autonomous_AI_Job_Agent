
import sqlite3
import hashlib
from database.db_manager import DB_PATH, init_db


def seed_demo_data():
    """Insert fictional demonstration jobs without duplicating them."""

    init_db()

    demo_jobs = [
        {
            "title": "Junior Python Developer",
            "company": "DemoTech Solutions",
            "location": "Hyderabad, India",
            "score": 8.5,
            "status": "new",
        },
        {
            "title": "Entry-Level Data Analyst",
            "company": "Sample Analytics",
            "location": "Remote, India",
            "score": 8.0,
            "status": "new",
        },
        {
            "title": "Junior Machine Learning Engineer",
            "company": "Fictional AI Labs",
            "location": "Bengaluru, India",
            "score": 7.5,
            "status": "manual_required",
        },
        {
            "title": "Python Backend Developer",
            "company": "Example Software",
            "location": "Remote, India",
            "score": 7.0,
            "status": "new",
        },
    ]

    with sqlite3.connect(DB_PATH) as conn:
        for index, job in enumerate(demo_jobs, start=1):
            url = f"https://example.com/demo-job-{index}"
            job_hash = hashlib.sha256(
                url.encode("utf-8")
            ).hexdigest()[:16]

            conn.execute(
                """
                INSERT OR IGNORE INTO applications (
                    job_hash, job_url, job_title, company,
                    location, portal, job_description,
                    status, relevance_score, scoring_status, notes
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    job_hash,
                    url,
                    job["title"],
                    job["company"],
                    job["location"],
                    "Demo",
                    "Fictional sample job for dashboard demonstration.",
                    job["status"],
                    job["score"],
                    "completed",
                    "DEMO DATA - fictional sample, not a real vacancy.",
                ),
            )

    print("Demo data preparation completed.")


if __name__ == "__main__":
    seed_demo_data()
