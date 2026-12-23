
from app.models import db, User, Team, Ticket


def login(client, username, password="TestPassword123"):
    return client.post(
        "/login",
        data={
            "username": username,
            "password": password
        }
    )


def create_ticket(
    test_user,
    assigned_team_id=None,
    status="Open",
    title="Test ticket"
):
    ticket = Ticket(
        title=title,
        description="Test ticket description",
        category="Network",
        priority="Medium",
        status=status,
        created_by=test_user.id,
        assigned_team_id=assigned_team_id
    )

    db.session.add(ticket)
    db.session.commit()

    return ticket


# ==================================
# USER: TICKET SUBMISSION
# ==================================

def test_user_can_submit_ticket(
    client, app, test_user, monkeypatch
):
    from app.routes import tickets as ticket_routes

    monkeypatch.setattr(
        ticket_routes,
        "predict_category",
        lambda description: ("Network", 0.95)
    )

    monkeypatch.setattr(
        ticket_routes,
        "predict_priority",
        lambda description: "High"
    )

    monkeypatch.setattr(
        ticket_routes,
        "recommend_similar_tickets",
        lambda title, description, resolved_tickets, top_n=3: []
    )

    login(client, "testuser")

    response = client.post(
        "/tickets/submit",
        data={
            "title": "Cannot connect to WiFi",
            "description": "My laptop cannot connect to the office WiFi."
        }
    )

    assert response.status_code == 200

    with app.app_context():
        ticket = Ticket.query.filter_by(
            title="Cannot connect to WiFi"
        ).first()

        assert ticket is not None
        assert ticket.category == "Network"
        assert ticket.priority == "High"
        assert ticket.status == "Open"
        assert ticket.created_by == test_user.id

        network_team = Team.query.filter_by(
            team_name="Network Support"
        ).first()

        assert ticket.assigned_team_id == network_team.id


def test_user_cannot_submit_empty_ticket(client, app, test_user):
    login(client, "testuser")

    response = client.post(
        "/tickets/submit",
        data={
            "title": "",
            "description": ""
        }
    )

    assert response.status_code == 302

    with app.app_context():
        assert Ticket.query.count() == 0


def test_agent_cannot_submit_ticket(client, test_agent):
    login(client, "testagent")

    response = client.get("/tickets/submit")

    assert response.status_code == 403


# ==================================
# USER: VIEW PERSONAL TICKETS
# ==================================

def test_user_can_view_own_tickets(
    client, app, test_user
):
    with app.app_context():
        create_ticket(
            test_user,
            title="My WiFi problem"
        )

    login(client, "testuser")

    response = client.get("/tickets/my-tickets")

    assert response.status_code == 200
    assert b"My WiFi problem" in response.data


def test_agent_cannot_view_user_tickets(
    client, test_agent
):
    login(client, "testagent")

    response = client.get("/tickets/my-tickets")

    assert response.status_code == 403


# ==================================
# AGENT: VIEW TEAM TICKETS
# ==================================

def test_agent_can_view_team_tickets(
    client, app, test_user, test_agent
):
    with app.app_context():
        create_ticket(
            test_user,
            assigned_team_id=test_agent.team_id,
            title="Team ticket"
        )

    login(client, "testagent")

    response = client.get("/tickets/agent")

    assert response.status_code == 200
    assert b"Team ticket" in response.data


def test_user_cannot_view_agent_tickets(
    client, test_user
):
    login(client, "testuser")

    response = client.get("/tickets/agent")

    assert response.status_code == 403


# ==================================
# AGENT: UPDATE TICKET STATUS
# ==================================

def test_agent_can_update_ticket_status(
    client, app, test_user, test_agent
):
    with app.app_context():
        ticket = create_ticket(
            test_user,
            assigned_team_id=test_agent.team_id
        )
        ticket_id = ticket.id

    login(client, "testagent")

    response = client.post(
        f"/tickets/agent/{ticket_id}",
        data={
            "status": "Resolved"
        }
    )

    assert response.status_code == 302

    with app.app_context():
        updated_ticket = db.session.get(Ticket, ticket_id)

        assert updated_ticket.status == "Resolved"


def test_agent_cannot_access_other_team_ticket(
    client, app, test_user, test_agent
):
    with app.app_context():
        other_team = Team.query.filter_by(
            team_name="Hardware Support"
        ).first()

        ticket = create_ticket(
            test_user,
            assigned_team_id=other_team.id
        )
        ticket_id = ticket.id

    login(client, "testagent")

    response = client.get(
        f"/tickets/agent/{ticket_id}"
    )

    assert response.status_code == 403


def test_agent_cannot_set_invalid_status(
    client, app, test_user, test_agent
):
    with app.app_context():
        ticket = create_ticket(
            test_user,
            assigned_team_id=test_agent.team_id
        )
        ticket_id = ticket.id

    login(client, "testagent")

    response = client.post(
        f"/tickets/agent/{ticket_id}",
        data={
            "status": "Cancelled"
        }
    )

    assert response.status_code == 302

    with app.app_context():
        updated_ticket = db.session.get(Ticket, ticket_id)

        assert updated_ticket.status == "Open"
