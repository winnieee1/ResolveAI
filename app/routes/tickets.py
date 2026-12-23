
from flask import (
    Blueprint, render_template, request,
    redirect, url_for, flash, abort
)
from flask_login import login_required, current_user
from sqlalchemy import or_

from app.models import db, Ticket, Team
from ml.classifier import (
    predict_category,
    predict_priority,
    recommend_similar_tickets
)

tickets = Blueprint("tickets", __name__)


# ==========================================
# USER: SUBMIT A TICKET
# ==========================================

@tickets.route("/tickets/submit", methods=["GET", "POST"])
@login_required
def submit_ticket():

    if current_user.role != "user":
        abort(403)

    if request.method == "POST":

        # Get form data
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()

        # Validate input
        if not title or not description:
            flash("Please fill in all required fields.", "danger")
            return redirect(url_for("tickets.submit_ticket"))

        if len(title) > 200:
            flash("Title cannot exceed 200 characters.", "danger")
            return redirect(url_for("tickets.submit_ticket"))

        # AI: Predict category and priority
        category, confidence = predict_category(description)
        priority = predict_priority(description)

        # Automatically assign support team
        team_mapping = {
            "Network": "Network Support",
            "Hardware": "Hardware Support",
            "Software": "Software Support",
            "Account": "Account Support"
        }

        team_name = team_mapping.get(category)

        assigned_team = Team.query.filter_by(
            team_name=team_name
        ).first() if team_name else None

        # Create new ticket
        new_ticket = Ticket(
            title=title,
            description=description,
            category=category,
            priority=priority,
            status="Open",
            created_by=current_user.id,
            assigned_team_id=assigned_team.id if assigned_team else None
        )

        db.session.add(new_ticket)
        db.session.commit()

        # Get resolved tickets, excluding the new ticket
        resolved_tickets = Ticket.query.filter_by(
            status="Resolved"
        ).filter(
            Ticket.id != new_ticket.id
        ).all()

        # Generate similar ticket recommendations
        recommendations = recommend_similar_tickets(
            title,
            description,
            resolved_tickets,
            top_n=3
        )

        # Display AI recommendation page
        return render_template(
            "ticket_recommendations.html",
            ticket=new_ticket,
            recommendations=recommendations
        )

    # Display submission form for GET request
    return render_template("submit_ticket.html")


# ==========================================
# USER: VIEW PERSONAL TICKETS
# ==========================================

@tickets.route("/tickets/my-tickets")
@login_required
def my_tickets():

    if current_user.role != "user":
        abort(403)

    user_tickets = Ticket.query.filter_by(
        created_by=current_user.id
    ).order_by(
        Ticket.created_at.desc()
    ).all()

    return render_template(
        "my_tickets.html",
        tickets=user_tickets
    )


# ==========================================
# AGENT: VIEW TEAM AND UNASSIGNED TICKETS
# ==========================================

@tickets.route("/tickets/agent")
@login_required
def agent_tickets():

    if current_user.role != "agent":
        abort(403)

    if current_user.team_id is None:
        flash(
            "Your account has not been assigned to a team.",
            "warning"
        )
        return redirect(url_for("dashboard.agent_dashboard"))

    agent_tickets_list = Ticket.query.filter(
        or_(
            Ticket.assigned_team_id == current_user.team_id,
            Ticket.assigned_team_id.is_(None)
        )
    ).order_by(
        Ticket.created_at.desc()
    ).all()

    return render_template(
        "agent_tickets.html",
        tickets=agent_tickets_list
    )


# ==========================================
# AGENT: VIEW TICKET DETAILS AND UPDATE STATUS
# ==========================================

@tickets.route(
    "/tickets/agent/<int:ticket_id>",
    methods=["GET", "POST"]
)
@login_required
def ticket_details(ticket_id):

    if current_user.role != "agent":
        abort(403)

    if current_user.team_id is None:
        abort(403)

    # Find ticket
    ticket = db.session.get(Ticket, ticket_id)

    if ticket is None:
        abort(404)

    # Agent can only access their team's or unassigned tickets
    if ticket.assigned_team_id is not None:
        if ticket.assigned_team_id != current_user.team_id:
            abort(403)

    # Update ticket status
    if request.method == "POST":

        new_status = request.form.get("status")

        allowed_statuses = [
            "Open",
            "In Progress",
            "Resolved"
        ]

        if new_status not in allowed_statuses:
            flash("Invalid ticket status.", "danger")
            return redirect(
                url_for(
                    "tickets.ticket_details",
                    ticket_id=ticket.id
                )
            )

        ticket.status = new_status
        db.session.commit()

        flash(
            "Ticket status updated successfully!",
            "success"
        )

        return redirect(
            url_for(
                "tickets.ticket_details",
                ticket_id=ticket.id
            )
        )

    return render_template(
        "ticket_details.html",
        ticket=ticket
    )
