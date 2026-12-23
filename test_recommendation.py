from app import create_app
from app.models import db, Ticket
from ml.classifier import recommend_similar_tickets

app = create_app()

with app.app_context():

    # Get resolved tickets from database
    resolved_tickets = Ticket.query.filter_by(
        status="Resolved"
    ).all()

# New ticket title
    new_title = "Cannot Connect to Office WiFi"

# New ticket description
    new_description = (
    "My laptop cannot connect to the office WiFi network. "
    "The connection keeps failing."
    )

    # Get recommendations
    recommendations = recommend_similar_tickets(
        new_title,
        new_description,
        resolved_tickets,
        top_n=3
    )

    print("\n========== SIMILAR TICKET RECOMMENDATIONS ==========")

    if not recommendations:
        print("No similar tickets found.")

    for index, result in enumerate(recommendations, start=1):

        ticket = result["ticket"]
        similarity = result["similarity"]

        print(f"\nRecommendation #{index}")
        print(f"Ticket ID: {ticket.id}")
        print(f"Title: {ticket.title}")
        print(f"Category: {ticket.category}")
        print(f"Similarity: {similarity}%")
        print(f"Status: {ticket.status}")

    print("\n====================================================")