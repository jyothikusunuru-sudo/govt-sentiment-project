from flask import Flask, render_template, request
from model import analyze_comment

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/analyze", methods=["GET", "POST"])
def analyze():
    if request.method == "POST":
        scheme = request.form["scheme"]
        comment = request.form["comment"]

        sentiment, suggestion = analyze_comment(comment)

        return render_template("results.html",
                               scheme=scheme,
                               sentiment=sentiment,
                               suggestion=suggestion)

    return render_template("analyze.html")

@app.route("/schemes")
def schemes():

    scheme_data = {
        "Rythu Bandhu": [
            "Financial support to farmers is very helpful.",
            "Payment delays are frequent and frustrating."
        ],
        "Kalyana Lakshmi": [
            "The scheme helped poor families immensely.",
            "Application approval process is very slow."
        ],
        "Dalit Bandhu": [
            "Empowering initiative for Dalit entrepreneurs.",
            "Funds distribution lacks transparency."
        ],
        "PM Awas Yojana": [
            "Affordable housing support is excellent.",
            "Construction quality needs improvement."
        ],
        "Ayushman Bharat": [
            "Healthcare access improved significantly.",
            "Hospital claim process is complicated."
        ],
        "PM Kisan Samman Nidhi": [
            "Direct income support is beneficial.",
            "Eligibility rules exclude many deserving farmers."
        ]
    }

    analyzed_schemes = {}

    for scheme, comments in scheme_data.items():
        results = []
        for comment in comments:
            sentiment, suggestion = analyze_comment(comment)
            results.append({
                "comment": comment,
                "sentiment": sentiment,
                "suggestion": suggestion
            })
        analyzed_schemes[scheme] = results

    return render_template("schemes.html", schemes=analyzed_schemes)

if __name__ == "__main__":
    app.run(debug=True)