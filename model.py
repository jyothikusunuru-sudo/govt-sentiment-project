import joblib

model = joblib.load("model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

positive_words = [
    "help", "helpful", "benefit", "beneficial",
    "improve", "improved", "excellent",
    "empower", "empowering", "support",
    "successful", "good", "great"
]

negative_words = [
    "delay", "slow", "complicated", "frustrating",
    "poor", "problem", "issue", "lacks",
    "exclude", "difficult", "corruption",
    "pending", "inefficient"
]

issue_suggestions = {
    "delay": "Improve fund disbursement timelines and reduce processing delays.",
    "slow": "Digitize workflows to speed up approvals.",
    "complicated": "Simplify application procedures and reduce documentation burden.",
    "poor": "Strengthen quality monitoring mechanisms.",
    "exclude": "Re-evaluate eligibility criteria to include deserving beneficiaries.",
    "lacks": "Increase transparency through public dashboards.",
    "default_negative": "Enhance implementation monitoring and grievance redressal.",
    "default_positive": "Continue effective implementation and expand coverage.",
    "neutral": "Improve outreach and awareness for better public engagement."
}

def analyze_comment(comment):

    comment_lower = comment.lower()

    positive_score = sum(word in comment_lower for word in positive_words)
    negative_score = sum(word in comment_lower for word in negative_words)

    # Determine sentiment
    if positive_score > negative_score:
        sentiment = "positive"
    elif negative_score > positive_score:
        sentiment = "negative"
    else:
        # fallback to ML
        vect = vectorizer.transform([comment])
        sentiment = model.predict(vect)[0]

    # Generate suggestion
    suggestion = ""

    if sentiment == "positive":
        suggestion = issue_suggestions["default_positive"]

    elif sentiment == "negative":
        found = False
        for word in negative_words:
            if word in comment_lower:
                suggestion = issue_suggestions.get(word, issue_suggestions["default_negative"])
                found = True
                break
        if not found:
            suggestion = issue_suggestions["default_negative"]

    else:
        suggestion = issue_suggestions["neutral"]

    return sentiment, suggestion