
from app import create_app
from app.models import db, Team

app = create_app()

teams = [
    {
        "team_name": "Network Support",
        "description": "Handles network and connectivity issues."
    },
    {
        "team_name": "Hardware Support",
        "description": "Handles computer and hardware issues."
    },
    {
        "team_name": "Software Support",
        "description": "Handles software and application issues."
    },
    {
        "team_name": "Account Support",
        "description": "Handles login and account issues."
    }
]

with app.app_context():
    db.create_all()

    for team_data in teams:
        existing_team = Team.query.filter_by(
            team_name=team_data["team_name"]
        ).first()

        if not existing_team:
            db.session.add(Team(**team_data))

    db.session.commit()

    print("Database tables created successfully!")
    print("Support teams initialized successfully!")
