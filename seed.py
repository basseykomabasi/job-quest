import sqlite3
from datetime import date

con = sqlite3.connect("jobs.db")

cur = con.cursor()

today = date.today().isoformat()

data = [("Meta", "Junior Developer", "Applied", "2026-09-02", "2026-10-02", "https://meta.com", "Big opportunity. Need to find housing", "v1", "Summer"),
        ("Microsoft", "Software Engineer", "Interview", "2026-09-10", "2026-10-10", "https://microsoft.com", "Refresh memory with microsoft apps", "v1", "Summer"),
        ("Anthropic", "Software Intern", "Applied", "2026-09-27", "2026-10-30", "https://anthropic.com", "Add past experience to portfolio", "v3", "8 month"),
        ("OpenAI", "Junior Developer", "Rejected", "2026-10-05", "2026-11-10", "https://openai.com", "Big opportunity. Need to find housing", "v3", "Summer"),
        ("Google", "Full Stack Engineer", "Saved", None, "2026-11-25", "https://google.com", "Dream Job. Talk to Mr. Jones", "v1", "Summer"),
        ("AMD", "Cloud Engineer", "Offer", "2026-11-11", "2026-12-15", "https://amd.com", "Take a supplementary computing course", "v2", "Winter term"),
        ("Netflix", "Data Analyst", "Rejected", today, "2027-01-30", "https://netflix.com", "Brush up on UI/UX design", "v4", "Summer")
        ]

cur.executemany("INSERT INTO applications(company, role, status, date_applied, follow_up, link, notes, resume_version, term) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)", data)

con.commit()

con.close()