from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from werkzeug.security import generate_password_hash, check_password_hash
from db import mysql

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/")
def home():
    if "user_id" in session:
        if session.get("role") == "admin":
            return redirect(url_for("admin.admin_dashboard"))
        return redirect(url_for("user.user_dashboard"))
    return redirect(url_for("auth.login"))

@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        full_name = request.form["full_name"].strip()
        email = request.form["email"].strip()
        phone = request.form["phone"].strip()
        password = request.form["password"]
        confirm_password = request.form["confirm_password"]

        if not full_name or not email or not password or not confirm_password:
            flash("Please fill in all required fields.", "danger")
            return redirect(url_for("auth.register"))

        if password != confirm_password:
            flash("Passwords do not match.", "danger")
            return redirect(url_for("auth.register"))

        hashed_password = generate_password_hash(password)

        cur = mysql.connection.cursor()

        cur.execute("SELECT id FROM users WHERE email = %s", (email,))
        existing_user = cur.fetchone()

        if existing_user:
            cur.close()
            flash("This email is already registered.", "danger")
            return redirect(url_for("auth.register"))

        cur.execute("""
            INSERT INTO users (full_name, email, password, phone, role, status)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (full_name, email, hashed_password, phone, "user", "active"))

        mysql.connection.commit()
        cur.close()

        flash("Account created successfully. Please log in.", "success")
        return redirect(url_for("auth.login"))

    return render_template("register.html")

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"].strip()
        password = request.form["password"]

        cur = mysql.connection.cursor()
        cur.execute("""
            SELECT id, full_name, email, password, role, status
            FROM users
            WHERE email = %s
        """, (email,))
        user = cur.fetchone()
        cur.close()

        if user:
            user_id = user[0]
            full_name = user[1]
            user_email = user[2]
            hashed_password = user[3]
            role = user[4]
            status = user[5]

            if status != "active":
                flash("Your account is not active.", "danger")
                return redirect(url_for("auth.login"))

            if check_password_hash(hashed_password, password):
                session["user_id"] = user_id
                session["full_name"] = full_name
                session["email"] = user_email
                session["role"] = role

                flash("Login successful.", "success")

                if role == "admin":
                    return redirect(url_for("admin.admin_dashboard"))
                return redirect(url_for("user.user_dashboard"))

        flash("Invalid email or password.", "danger")
        return redirect(url_for("auth.login"))

    return render_template("login.html")

@auth_bp.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "info")
    return redirect(url_for("auth.login"))