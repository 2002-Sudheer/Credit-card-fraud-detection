from flask import Blueprint, render_template, request, redirect, url_for, session
import mysql.connector
from werkzeug.security import generate_password_hash, check_password_hash
from config import DB_HOST, DB_USER, DB_PASSWORD, DB_NAME

auth = Blueprint("auth", __name__)

# Database Connection
def get_db_connection():
    return mysql.connector.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME
    )

# Signup Route
@auth.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form.get("username")
        email = request.form.get("email")
        password = request.form.get("password")
        hashed_password = generate_password_hash(password)

        db = None
        cursor = None

        try:
            db = get_db_connection()
            cursor = db.cursor()
            cursor.execute(
                "INSERT INTO user (username, email, password) VALUES (%s, %s, %s)",
                (username, email, hashed_password)
            )
            db.commit()
        except Exception as e:
            return f"❌ Database Error: {e}", 500
        finally:
            if cursor:
                cursor.close()
            if db:
                db.close()

        return redirect(url_for("auth.login"))

    return render_template("signup.html")

# Login Route
@auth.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        if not email or not password:
            return "Email and password are required!", 400

        user = None
        try:
            db = get_db_connection()
            cursor = db.cursor(dictionary=True)
            cursor.execute("SELECT * FROM user WHERE email = %s", (email,))
            user = cursor.fetchone()
        except Exception as e:
            return f"❌ Database Error: {e}", 500
        finally:
            if cursor:
                cursor.close()
            if db:
                db.close()

        if user and check_password_hash(user["password"], password):
            session["user_id"] = user["id"]
            return redirect(url_for("ml.input_form"))  # ✅ Now matches endpoint in ml.py
        else:
            return "Invalid email or password", 401

    return render_template("login.html")

# Reset Password Route
@auth.route("/reset-password", methods=["GET", "POST"])
def reset_password():
    if request.method == "POST":
        email = request.form.get("email")
        new_password = request.form.get("new_password")

        if not email or not new_password:
            return "Email and new password required!", 400

        hashed_password = generate_password_hash(new_password)

        db = None
        cursor = None

        try:
            db = get_db_connection()
            cursor = db.cursor()
            cursor.execute("UPDATE user SET password = %s WHERE email = %s", (hashed_password, email))
            db.commit()
        except Exception as e:
            return f"❌ Database Error: {e}", 500
        finally:
            if cursor:
                cursor.close()
            if db:
                db.close()

        return redirect(url_for("auth.login"))

    return render_template("forgot_password.html")

# Logout
@auth.route("/logout")
def logout():
    session.pop("user_id", None)
    return redirect(url_for("auth.login"))
