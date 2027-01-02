import sqlite3

con = sqlite3.connect("jobs.db")

cur = con.cursor()

cur.execute("""
    CREATE TABLE IF NOT EXISTS applications(
        id INTEGER PRIMARY KEY, 
        company TEXT NOT NULL, 
        role TEXT, 
        status TEXT, 
        date_applied TEXT, 
        follow_up TEXT, 
        link TEXT,  
        resume_version TEXT, 
        term TEXT,
        duration TEXT,
        job_type TEXT,
        location TEXT,
        notes TEXT
    )
""")

con.commit()

con.close()