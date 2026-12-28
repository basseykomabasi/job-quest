from flask import Flask, render_template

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

if __name__ == "__main__":
    app.run(debug=True)