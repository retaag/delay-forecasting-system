from flask import Blueprint, render_template, session, redirect, url_for
from db import mysql

user_bp = Blueprint("user", __name__)

@user_bp.route("/dashboard")
def user_dashboard():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    if session.get("role") != "user":
        return redirect(url_for("auth.login"))

    user_id = session["user_id"]

    cur = mysql.connection.cursor()

    cur.execute("SELECT COUNT(*) FROM predictions WHERE user_id = %s", (user_id,))
    total_predictions = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM predictions WHERE user_id = %s AND domain = 'flight'", (user_id,))
    flight_count = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM predictions WHERE user_id = %s AND domain = 'transport'", (user_id,))
    transport_count = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM predictions WHERE user_id = %s AND domain = 'hospital'", (user_id,))
    hospital_count = cur.fetchone()[0]

    cur.execute("""
        SELECT domain, delay_status, estimated_delay_minutes, created_at
        FROM predictions
        WHERE user_id = %s
        ORDER BY created_at DESC
        LIMIT 5
    """, (user_id,))
    recent_predictions = cur.fetchall()

    cur.close()

    return render_template(
        "dashboard.html",
        name=session.get("full_name"),
        total_predictions=total_predictions,
        flight_count=flight_count,
        transport_count=transport_count,
        hospital_count=hospital_count,
        recent_predictions=recent_predictions
    )


@user_bp.route("/history")
def prediction_history():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    if session.get("role") != "user":
        return redirect(url_for("auth.login"))

    user_id = session["user_id"]

    cur = mysql.connection.cursor()
    cur.execute("""
        SELECT
            id,
            domain,
            delay_status,
            estimated_delay_minutes,
            probability_percentage,
            risk_level,
            total_score,
            created_at
        FROM predictions
        WHERE user_id = %s
        ORDER BY created_at DESC
    """, (user_id,))
    history = cur.fetchall()
    cur.close()

    return render_template("history.html", history=history)


@user_bp.route("/prediction/details/<int:prediction_id>")
def prediction_details(prediction_id):
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    if session.get("role") != "user":
        return redirect(url_for("auth.login"))

    user_id = session["user_id"]

    cur = mysql.connection.cursor()
    cur.execute("""
        SELECT
            domain,
            delay_status,
            estimated_delay_minutes,
            probability_percentage,
            risk_level,
            total_score,
            recommendation,
            created_at
        FROM predictions
        WHERE id = %s AND user_id = %s
    """, (prediction_id, user_id))

    prediction = cur.fetchone()
    cur.close()

    if not prediction:
        return redirect(url_for("user.prediction_history"))

    return render_template("prediction_details.html", prediction=prediction)