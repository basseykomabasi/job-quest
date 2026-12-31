import sqlite3
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route("/")
def home():
    con = sqlite3.connect("jobs.db")
    con.row_factory = sqlite3.Row
    cur = con.cursor()
    cur.execute("SELECT * FROM applications")
    applications = cur.fetchall()
    con.close()
    return render_template("index.html", applications=applications)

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

@app.route("/delete/<int:id>", methods=["POST"])
def delete(id):
    con = sqlite3.connect("jobs.db")
    cur = con.cursor()
    cur.execute("DELETE FROM applications WHERE id = ?", (id,))
    con.commit()
    con.close()
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)