import sqlite3
from flask import Flask, render_template, request, redirect, url_for
from datetime import date

app = Flask(__name__)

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

@app.route("/add", methods=["POST"])
def add():
    company = request.form["company"]
    status = request.form["status"]
    con = sqlite3.connect("jobs.db")
    cur = con.cursor()
    cur.execute("INSERT INTO applications(company, status) VALUES (?, ?)", (company, status))
    con.commit()
    con.close()
    return redirect(url_for("home"))

@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    if request.method == "POST":
        company = request.form["company"]
        role = request.form["role"]
        follow_up = request.form["follow_up"]
        status = request.form["status"]
        con = sqlite3.connect("jobs.db")
        cur = con.cursor()
        cur.execute("UPDATE applications SET company = ?, role = ?, status = ?, follow_up = ? WHERE id = ?", (company, role, status, follow_up, id))
        con.commit()
        con.close()
        return redirect(url_for("home"))
    con = sqlite3.connect("jobs.db")
    con.row_factory = sqlite3.Row
    cur = con.cursor()
    cur.execute("SELECT * FROM applications WHERE id = ?", (id,))
    application = cur.fetchone()
    con.close()
    return render_template("edit.html", application=application)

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