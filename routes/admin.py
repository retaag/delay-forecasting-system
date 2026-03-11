from flask import Blueprint, render_template, session, redirect, url_for, request, flash
from db import mysql

admin_bp = Blueprint("admin", __name__)


@admin_bp.route("/admin/dashboard")
def admin_dashboard():

    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    if session.get("role") != "admin":
        return redirect(url_for("auth.login"))

    cur = mysql.connection.cursor()

    # total users
    cur.execute("SELECT COUNT(*) FROM users")
    users_count = cur.fetchone()[0]

    # total predictions
    cur.execute("SELECT COUNT(*) FROM predictions")
    predictions_count = cur.fetchone()[0]

    # flight predictions
    cur.execute("SELECT COUNT(*) FROM predictions WHERE domain='flight'")
    flight_count = cur.fetchone()[0]

    # transport predictions
    cur.execute("SELECT COUNT(*) FROM predictions WHERE domain='transport'")
    transport_count = cur.fetchone()[0]

    # hospital predictions
    cur.execute("SELECT COUNT(*) FROM predictions WHERE domain='hospital'")
    hospital_count = cur.fetchone()[0]

    # latest activity
    cur.execute("""
        SELECT users.full_name, predictions.domain, predictions.delay_status, predictions.created_at
        FROM predictions
        JOIN users ON users.id = predictions.user_id
        ORDER BY predictions.created_at DESC
        LIMIT 10
    """)
    recent_activity = cur.fetchall()

    cur.close()

    return render_template(
        "admin_dashboard.html",
        users_count=users_count,
        predictions_count=predictions_count,
        flight_count=flight_count,
        transport_count=transport_count,
        hospital_count=hospital_count,
        recent_activity=recent_activity
    )


@admin_bp.route("/admin/users")
def manage_users():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    if session.get("role") != "admin":
        return redirect(url_for("auth.login"))

    cur = mysql.connection.cursor()
    cur.execute("""
        SELECT id, full_name, email, role, status, created_at
        FROM users
        ORDER BY created_at DESC
    """)
    users = cur.fetchall()
    cur.close()

    return render_template("manage_users.html", users=users)


@admin_bp.route("/admin/users/update-status/<int:user_id>", methods=["POST"])
def update_user_status(user_id):
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    if session.get("role") != "admin":
        return redirect(url_for("auth.login"))

    new_status = request.form.get("status")

    if new_status not in ["active", "inactive", "blocked"]:
        flash("Invalid status value.", "danger")
        return redirect(url_for("admin.manage_users"))

    # منع الأدمن من تعطيل نفسه
    if user_id == session.get("user_id"):
        flash("You cannot change your own account status.", "danger")
        return redirect(url_for("admin.manage_users"))

    cur = mysql.connection.cursor()
    cur.execute("UPDATE users SET status = %s WHERE id = %s", (new_status, user_id))
    mysql.connection.commit()
    cur.close()

    flash("User status updated successfully.", "success")
    return redirect(url_for("admin.manage_users"))