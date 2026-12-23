from types import SimpleNamespace

from ml.classifier import recommend_similar_tickets


def create_ticket(ticket_id, title, description):
    return SimpleNamespace(
        id=ticket_id,
        title=title,
        description=description
    )


def test_recommend_similar_tickets():

    new_title = "WiFi Connection Problem"

    new_description = (
        "My WiFi connection keeps disconnecting"
    )

    resolved_tickets = [
        create_ticket(
            1,
            "WiFi Connection Keeps Disconnecting",
            "WiFi connection keeps disconnecting "
            "from the internet"
        ),
        create_ticket(
            2,
            "Printer Cannot Print",
            "The printer cannot print documents"
        ),
        create_ticket(
            3,
            "Laptop Wireless Network Problem",
            "Laptop cannot connect to wireless network"
        ),
    ]

    recommendations = recommend_similar_tickets(
        new_title,
        new_description,
        resolved_tickets,
        top_n=3
    )

    assert len(recommendations) > 0
    assert len(recommendations) <= 3

    scores = [
        item["similarity"]
        for item in recommendations
    ]

    assert scores == sorted(scores, reverse=True)

    assert recommendations[0]["ticket"].id == 1

    assert all(score > 0 for score in scores)


def test_no_resolved_tickets():

    recommendations = recommend_similar_tickets(
        "WiFi Connection Problem",
        "WiFi connection keeps failing",
        [],
        top_n=3
    )

    assert recommendations == []


def test_empty_ticket_descriptions():

    resolved_tickets = [
        create_ticket(1, "Empty Ticket 1", ""),
        create_ticket(2, "Empty Ticket 2", "   ")
    ]

    recommendations = recommend_similar_tickets(
        "WiFi Connection Problem",
        "WiFi connection keeps failing",
        resolved_tickets,
        top_n=3
    )

    assert recommendations == []