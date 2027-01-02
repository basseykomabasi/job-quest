import sqlite3
from flask import Flask, render_template, request, redirect, url_for
from datetime import date

app = Flask(__name__)

def get_terms():
    year = date.today().year
    terms = [""]
    for y in range(year, year + 3):
        for season in ["Winter", "Summer", "Fall"]:
            terms.append(f"{season} {y}")
    return terms

@app.route("/")
def home():
    con = sqlite3.connect("jobs.db")
    con.row_factory = sqlite3.Row
    cur = con.cursor()
    cur.execute("SELECT * FROM applications")
    applications = cur.fetchall()
    today = date.today().isoformat()
    cur.execute("""
        SELECT * FROM applications 
        WHERE follow_up <= ? AND follow_up != '' AND status != 'Rejected'
        ORDER BY follow_up ASC
    """, (today,))
    due = cur.fetchall()
    con.close()
    return render_template("index.html", applications=applications, due=due)

@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        company = request.form["company"]
        status = request.form["status"]
        role = request.form["role"]
        date_applied = request.form["date_applied"]
        follow_up = request.form["follow_up"]
        link = request.form["link"]
        resume_version = request.form["resume_version"]
        term = request.form["term"]
        duration = request.form["duration"]
        job_type = request.form["job_type"]
        location = request.form["location"]
        notes = request.form["notes"]
        con = sqlite3.connect("jobs.db")
        cur = con.cursor()
        cur.execute("""
            INSERT INTO applications(
                company, role, status, date_applied, follow_up, link, resume_version, term, duration, job_type, location, notes
            ) 
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (company, role, status, date_applied, follow_up, link, resume_version, term, duration, job_type, location, notes))
        con.commit()
        con.close()
        return redirect(url_for("home"))
    return render_template("form.html", application={}, terms=get_terms())

@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    if request.method == "POST":
        company = request.form["company"]
        status = request.form["status"]
        role = request.form["role"]
        date_applied = request.form["date_applied"]
        follow_up = request.form["follow_up"]
        link = request.form["link"]
        resume_version = request.form["resume_version"]
        term = request.form["term"]
        duration = request.form["duration"]
        job_type = request.form["job_type"]
        location = request.form["location"]
        notes = request.form["notes"]
        con = sqlite3.connect("jobs.db")
        cur = con.cursor()
        cur.execute("""
            UPDATE applications 
            SET company = ?, role = ?, status = ?, date_applied = ?, follow_up = ?, link = ?, resume_version = ?, term = ?, duration = ?, job_type = ?, location = ?, notes = ?  
            WHERE id = ?
        """, (company, role, status, date_applied, follow_up, link, resume_version, term, duration, job_type, location, notes, id))
        con.commit()
        con.close()
        return redirect(url_for("home"))
    con = sqlite3.connect("jobs.db")
    con.row_factory = sqlite3.Row
    cur = con.cursor()
    cur.execute("SELECT * FROM applications WHERE id = ?", (id,))
    application = cur.fetchone()
    con.close()
    return render_template("form.html", application=application, terms=get_terms())

@app.route("/delete/<int:id>", methods=["POST"])
def delete(id):
    con = sqlite3.connect("jobs.db")
    cur = con.cursor()
    cur.execute("DELETE FROM applications WHERE id = ?", (id,))
    con.commit()
    con.close()
    return redirect(url_for("home"))

@app.route("/done/<int:id>", methods=["POST"])
def done(id):
    con = sqlite3.connect("jobs.db")
    cur = con.cursor()
    cur.execute("UPDATE applications SET follow_up = ? WHERE id = ?", ('', id,))
    con.commit()
    con.close()
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)