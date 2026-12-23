
from app.models import db, User


# Helper function for login
def login(client, username, password):
    return client.post(
        "/login",
        data={
            "username": username,
            "password": password
        },
        follow_redirects=False
    )


# ==============================
# REGISTRATION TESTS
# ==============================

def test_user_registration(client):

    response = client.post(
        "/register",
        data={
            "username": "newuser",
            "email": "newuser@example.com",
            "password": "Password123",
            "confirm_password": "Password123"
        }
    )

    assert response.status_code == 302

    user = User.query.filter_by(
        username="newuser"
    ).first()

    assert user is not None
    assert user.role == "user"


def test_registration_password_mismatch(client):

    response = client.post(
        "/register",
        data={
            "username": "newuser",
            "email": "newuser@example.com",
            "password": "Password123",
            "confirm_password": "Different123"
        }
    )

    assert response.status_code == 302

    user = User.query.filter_by(
        username="newuser"
    ).first()

    assert user is None


# ==============================
# LOGIN TESTS
# ==============================

def test_user_login(client, test_user):

    response = login(
        client,
        "testuser",
        "TestPassword123"
    )

    assert response.status_code == 302
    assert response.location.endswith("/dashboard")


def test_invalid_password(client, test_user):

    response = login(
        client,
        "testuser",
        "WrongPassword123"
    )

    assert response.status_code == 200


# ==============================
# USER ACCESS CONTROL
# ==============================

def test_user_can_access_user_dashboard(
    client, test_user
):

    login(
        client,
        "testuser",
        "TestPassword123"
    )

    response = client.get("/dashboard/user")

    assert response.status_code == 200


def test_user_cannot_access_agent_dashboard(
    client, test_user
):

    login(
        client,
        "testuser",
        "TestPassword123"
    )

    response = client.get("/dashboard/agent")

    assert response.status_code == 403


# ==============================
# AGENT ACCESS CONTROL
# ==============================

def test_agent_can_access_agent_dashboard(
    client, test_agent
):

    login(
        client,
        "testagent",
        "TestPassword123"
    )

    response = client.get("/dashboard/agent")

    assert response.status_code == 200


def test_agent_cannot_access_user_dashboard(
    client, test_agent
):

    login(
        client,
        "testagent",
        "TestPassword123"
    )

    response = client.get("/dashboard/user")

    assert response.status_code == 403


# ==============================
# UNAUTHENTICATED ACCESS
# ==============================

def test_unauthenticated_user_redirected_to_login(
    client
):

    response = client.get("/dashboard/user")

    assert response.status_code == 302
    assert "/login" in response.location
