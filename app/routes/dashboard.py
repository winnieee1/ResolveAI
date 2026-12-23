from flask import Blueprint, render_template, redirect, url_for, abort
from flask_login import login_required, current_user

from app.models import db, Ticket

dashboard = Blueprint("dashboard", __name__)


@dashboard.route("/dashboard")
@login_required
def index():

    if current_user.role == "user":
        return redirect(url_for("dashboard.user_dashboard"))

    elif current_user.role == "agent":
        return redirect(url_for("dashboard.agent_dashboard"))

    return abort(403)


# Shared function for dashboard statistics
def get_ticket_statistics(query):

    total_tickets = query.count()

    open_tickets = query.filter_by(status="Open").count()

    in_progress_tickets = query.filter_by(
        status="In Progress"
    ).count()

    resolved_tickets = query.filter_by(
        status="Resolved"
    ).count()

    # Category distribution
    category_results = (
        query.with_entities(
            Ticket.category,
            db.func.count(Ticket.id)
        )
        .filter(Ticket.category.isnot(None))
        .group_by(Ticket.category)
        .all()
    )

    category_labels = [row[0] for row in category_results]
    category_counts = [row[1] for row in category_results]

    # Priority distribution
    priority_results = (
        query.with_entities(
            Ticket.priority,
            db.func.count(Ticket.id)
        )
        .filter(Ticket.priority.isnot(None))
        .group_by(Ticket.priority)
        .all()
    )

    priority_labels = [row[0] for row in priority_results]
    priority_counts = [row[1] for row in priority_results]

    return {
        "total_tickets": total_tickets,
        "open_tickets": open_tickets,
        "in_progress_tickets": in_progress_tickets,
        "resolved_tickets": resolved_tickets,
        "category_labels": category_labels,
        "category_counts": category_counts,
        "priority_labels": priority_labels,
        "priority_counts": priority_counts
    }


# USER DASHBOARD
@dashboard.route("/dashboard/user")
@login_required
def user_dashboard():

    if current_user.role != "user":
        return abort(403)

    user_tickets = Ticket.query.filter_by(
        created_by=current_user.id
    )

    statistics = get_ticket_statistics(user_tickets)

    return render_template(
        "user_dashboard.html",
        **statistics
    )


# AGENT DASHBOARD
@dashboard.route("/dashboard/agent")
@login_required
def agent_dashboard():

    if current_user.role != "agent":
        return abort(403)

    if current_user.team_id is None:
        statistics = get_ticket_statistics(
            Ticket.query.filter(False)
        )
    else:
        team_tickets = Ticket.query.filter_by(
            assigned_team_id=current_user.team_id
        )

        statistics = get_ticket_statistics(team_tickets)

    return render_template(
        "agent_dashboard.html",
        **statistics
    )