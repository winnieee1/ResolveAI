
from getpass import getpass

from app import create_app
from app.models import db, User

app = create_app()

with app.app_context():
    agent = User.query.filter_by(username="agent1").first()

    if not agent:
        print("Agent account not found.")
    else:
        password = getpass("Enter Agent password: ")
        confirm_password = getpass("Confirm Agent password: ")

        if len(password) < 8:
            print("Password must contain at least 8 characters.")

        elif password != confirm_password:
            print("Passwords do not match.")

        else:
            agent.set_password(password)
            db.session.commit()
            print("Agent password updated successfully!")
