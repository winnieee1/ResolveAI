from datetime import datetime, timezone

from flask_login import UserMixin
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()


class Team(db.Model):
    __tablename__ = "teams"

    id = db.Column(db.Integer, primary_key=True)
    team_name = db.Column(db.String(100), unique=True, nullable=False)
    description = db.Column(db.Text)

    users = db.relationship(
        "User",
        back_populates="team",
        foreign_keys="User.team_id"
    )

    tickets = db.relationship(
        "Ticket",
        back_populates="assigned_team"
    )


class User(UserMixin, db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False, default="user")

    team_id = db.Column(db.Integer, db.ForeignKey("teams.id"))
    created_at = db.Column(
        db.DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )

    team = db.relationship(
        "Team",
        back_populates="users",
        foreign_keys=[team_id]
    )

    created_tickets = db.relationship(
        "Ticket",
        back_populates="creator",
        foreign_keys="Ticket.created_by"
    )

    assigned_tickets = db.relationship(
        "Ticket",
        back_populates="assigned_agent",
        foreign_keys="Ticket.assigned_agent_id"
    )

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


class Ticket(db.Model):
    __tablename__ = "tickets"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)

    category = db.Column(db.String(50))
    priority = db.Column(db.String(20))
    status = db.Column(db.String(20), nullable=False, default="Open")

    created_by = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    assigned_team_id = db.Column(
        db.Integer,
        db.ForeignKey("teams.id")
    )

    assigned_agent_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id")
    )

    created_at = db.Column(
        db.DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )

    updated_at = db.Column(
        db.DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc)
    )

    creator = db.relationship(
        "User",
        back_populates="created_tickets",
        foreign_keys=[created_by]
    )

    assigned_agent = db.relationship(
        "User",
        back_populates="assigned_tickets",
        foreign_keys=[assigned_agent_id]
    )

    assigned_team = db.relationship(
        "Team",
        back_populates="tickets"
    )
