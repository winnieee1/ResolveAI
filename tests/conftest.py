
import pytest

from app import create_app
from app.models import db, User, Team


@pytest.fixture
def app():

    test_app = create_app({
        "TESTING": True,
        "SECRET_KEY": "test-secret-key",
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
        "SQLALCHEMY_TRACK_MODIFICATIONS": False,
        "WTF_CSRF_ENABLED": False
    })

    with test_app.app_context():

        # Create test database tables
        db.create_all()

        # Create support teams
        teams = [
            Team(
                team_name="Network Support",
                description="Handles network-related issues"
            ),
            Team(
                team_name="Hardware Support",
                description="Handles hardware-related issues"
            ),
            Team(
                team_name="Software Support",
                description="Handles software-related issues"
            ),
            Team(
                team_name="Account Support",
                description="Handles account-related issues"
            )
        ]

        db.session.add_all(teams)
        db.session.commit()

        yield test_app

        # Clean up test database
        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def test_user(app):

    user = User(
        username="testuser",
        email="testuser@example.com",
        role="user"
    )

    user.set_password("TestPassword123")

    db.session.add(user)
    db.session.commit()

    return user


@pytest.fixture
def test_agent(app):

    agent = User(
        username="testagent",
        email="testagent@example.com",
        role="agent",
        team_id=1
    )

    agent.set_password("TestPassword123")

    db.session.add(agent)
    db.session.commit()

    return agent
