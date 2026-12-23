import os
import joblib

MODEL_PATH = os.path.join(
    os.path.dirname(__file__),
    "ticket_classifier.pkl"
)

# Load trained model
model = joblib.load(MODEL_PATH)


def predict_category(description):
    """
    Predict the category of a support ticket.
    """

    prediction = model.predict([description])[0]

    probabilities = model.predict_proba([description])[0]
    confidence = max(probabilities)

    return prediction, confidence

def predict_priority(description):
    """
    Predict ticket priority using rule-based classification.
    """

    text = description.lower()

    high_keywords = [
    "server down",
    "server is down",
    "server is completely down",
    "system down",
    "system is down",
    "network outage",
    "completely unable",
    "security breach",
    "data loss",
    "critical",
    "emergency",
    "urgent",
    "cannot access entire system"
    ]

    medium_keywords = [
    "not working",
    "keeps crashing",
    "connection failed",
    "slow",
    "error",
    "unable to connect",
    "cannot connect",
    "keeps disconnecting",
    "keeps dropping",
    "connection keeps dropping",
    "intermittent",
    "frequently disconnects"
]

    if any(keyword in text for keyword in high_keywords):
        return "High"

    elif any(keyword in text for keyword in medium_keywords):
        return "Medium"

    else:
        return "Low"
    
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def recommend_similar_tickets(title, description, resolved_tickets, top_n=3):
    """
    Recommend similar resolved tickets using TF-IDF
    and Cosine Similarity.
    """

    if not title or not description or not resolved_tickets:
        return []

    valid_tickets = [
        ticket for ticket in resolved_tickets
        if ticket.description and ticket.description.strip()
    ]

    if not valid_tickets:
        return []

    new_ticket_text = f"{title} {description}"

    ticket_texts = [
        f"{ticket.title or ''} {ticket.description}"
        for ticket in valid_tickets
    ]

    all_descriptions = [new_ticket_text] + ticket_texts

    vectorizer = TfidfVectorizer(
        lowercase=True,
        stop_words="english",
        ngram_range=(1, 2)
    )

    try:
        tfidf_matrix = vectorizer.fit_transform(all_descriptions)
    except ValueError:
        return []

    similarity_scores = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:]
    )[0]

    ranked_indices = similarity_scores.argsort()[::-1]

    recommendations = []

    for index in ranked_indices:

        score = float(similarity_scores[index])

        if score <= 0:
            continue

        recommendations.append({
            "ticket": valid_tickets[index],
            "similarity": round(score * 100, 2)
        })

        if len(recommendations) >= top_n:
            break

    return recommendations