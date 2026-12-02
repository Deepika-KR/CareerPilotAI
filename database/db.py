
import sqlite3

DB_NAME = "careerpilot.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def create_table():
    conn = get_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS jobs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company TEXT NOT NULL,
            job_title TEXT NOT NULL,
            location TEXT,
            job_url TEXT,
            applied_date TEXT,
            status TEXT,
            notes TEXT
        )
    """)

    conn.commit()
    conn.close()


def add_job(company, title, location,
            url, applied_date, status, notes):

    conn = get_connection()

    conn.execute("""
        INSERT INTO jobs
        (company, job_title, location, job_url,
         applied_date, status, notes)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        company, title, location,
        url, applied_date, status, notes
    ))

    conn.commit()
    conn.close()


def get_all_jobs():
    conn = get_connection()

    cursor = conn.execute(
        "SELECT * FROM jobs ORDER BY id DESC"
    )

    jobs = cursor.fetchall()
    conn.close()

    return jobs


def delete_job(job_id):
    conn = get_connection()

    conn.execute(
        "DELETE FROM jobs WHERE id = ?",
        (job_id,)
    )

    conn.commit()
    conn.close()


def update_status(job_id, status):
    conn = get_connection()

    conn.execute(
        "UPDATE jobs SET status = ? WHERE id = ?",
        (status, job_id)
    )

    conn.commit()
    conn.close()
