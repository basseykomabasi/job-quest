from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

applications = [{"company": "Meta", "status": "Applied"},
                {"company": "Microsoft", "status": "Interview"},
                {"company": "Anthropic", "status": "Applied"},
                {"company": "OpenAI", "status": "Rejected"},
                {"company": "Google", "status": "Saved"},
                {"company": "AMD", "status": "Offer"},
                {"company": "Netflix", "status": "Rejected"},
                ]

@app.route("/")
def home():
    return render_template("index.html", applications=applications)

@app.route("/add", methods=["POST"])
def add():
    company = request.form["company"]
    status = request.form["status"]
    application = {"company": company, "status": status}
    applications.append(application)
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)