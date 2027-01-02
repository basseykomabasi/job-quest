import sqlite3
from datetime import date

con = sqlite3.connect("jobs.db")

cur = con.cursor()

today = date.today().isoformat()

data = [("Meta", "Junior Developer", "Applied", "2026-09-02", "2026-10-02", "https://meta.com", "v1", "Summer 2027", "8 months", "Internship / Co-op", "On-Site", "Big opportunity. Need to find housing"),
        ("Microsoft", "Software Engineer", "Interview", "2026-09-10", "2026-10-10", "https://microsoft.com", "v1", "Summer 2027", "4 months", "Freelance / Contract", "Remote", "Refresh memory with microsoft apps"),
        ("Anthropic", "Software Intern", "Applied", "2026-09-27", "2026-10-30", "https://anthropic.com", "v3", "Fall 2027", "8 months", "Apprenticeship", "Hybrid", "Add past experience to portfolio"),
        ("OpenAI", "Junior Developer", "Rejected", "2026-10-05", "2026-11-10", "https://openai.com", "v3", "Fall 2021", "4 months", "Part-Time", "On-Site", "Big opportunity. Need to find housing"),
        ("Google", "Full Stack Engineer", "Saved", None, "2026-11-25", "https://google.com", "v1", "Summer 2027", "12 months", "Full-Time", "On-Site", "Dream Job. Talk to Mr. Jones"),
        ("AMD", "Cloud Engineer", "Offer", "2026-11-11", "2026-12-15", "https://amd.com", "v2", "Winter 2027", "8 months", "Temporary / Seasonal", "Hybrid", "Take a supplementary computing course"),
        ("Netflix", "Data Analyst", "Rejected", today, "2027-01-30", "https://netflix.com", "v4", "Winter 2027", "16 months", "Volunteering", "Remote", "Brush up on UI/UX design")
        ]

cur.executemany("INSERT INTO applications(company, role, status, date_applied, follow_up, link, resume_version, term, duration, job_type, location, notes) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", data)

con.commit()

con.close()