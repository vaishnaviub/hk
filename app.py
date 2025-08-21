from flask import Flask, render_template, request, jsonify
import time
import random
from flask import Flask, render_template, request, redirect, url_for, session
import numpy as np
import pickle
import mysql.connector
from mysql.connector import Error
from os import getenv
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY")

# ---------------- MYSQL CONNECTION ----------------
import pymysql

def get_db_connection():
    return pymysql.connect(
        host=os.getenv("MYSQL_HOST"),
        user=os.getenv("MYSQL_USER"),
        password=os.getenv("MYSQL_PASSWORD"),
        database=os.getenv("MYSQL_DATABASE"),
        cursorclass=pymysql.cursors.DictCursor  # easier to use
    )

@app.route('/')
def index():
    return render_template('index_login.html')

@app.route("/home")
def home():
    if "user" not in session:
        return redirect(url_for("index"))
    return render_template("index.html", user=session["user"])


# ---------------- SIGNUP ----------------
@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]
        confirm = request.form["confirm"]

        if password != confirm:
            return "Passwords do not match! <a href='/'>Go back</a>"

        try:
            conn = get_db_connection()
            cursor = conn.cursor()

            # Check if user already exists
            cursor.execute("SELECT * FROM users WHERE username=%s OR email=%s", (username, email))
            existing = cursor.fetchone()
            if existing:
                return "User already exists! <a href='/'>Go back</a>"

            # Insert new user
            cursor.execute("INSERT INTO users (username, email, password) VALUES (%s, %s, %s)",
                           (username, email, password))
            conn.commit()
            cursor.close()
            conn.close()

            session["user"] = username
            return redirect(url_for("home"))

        except Error as e:
            return f"Database error: {e}"

    return redirect(url_for("index"))


# ---------------- SIGNIN ----------------
@app.route("/signin", methods=["POST"])
def signin():
    username = request.form["username"]
    password = request.form["password"]

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM users WHERE username=%s AND password=%s", (username, password))
        user = cursor.fetchone()

        cursor.close()
        conn.close()

        if user:
            session["user"] = username
            return redirect(url_for("home"))
        else:
            return "Invalid login! <a href='/'>Try again</a>"

    except Error as e:
        return f"Database error: {e}"


@app.route('/scan', methods=['POST'])
def scan():
    data = request.get_json()
    url = data.get('url')

    # Simulated scanning delay
    time.sleep(2)

    # Generate mock results
    results = {
        "overall_score": random.randint(65, 90),
        "categories": {
            "security": {
                "score": random.randint(60, 85),
                "issues": random.randint(3, 8),
                "description": "Vulnerability assessment and security headers analysis"
            },
            "performance": {
                "score": random.randint(60, 85),
                "issues": random.randint(3, 8),
                "description": "Core Web Vitals and speed optimization",
                "load_time": f"{round(random.uniform(1.5, 4.0), 1)}s"
            },
            "seo": {
                "score": random.randint(60, 85),
                "issues": random.randint(2, 6),
                "description": "Search engine optimization and meta data analysis"
            },
            "accessibility": {
                "score": random.randint(60, 85),
                "issues": random.randint(2, 6),
                "description": "WCAG compliance and usability assessment"
            }
        }
    }

    return jsonify(results)


if __name__ == '__main__':
    app.run(debug=True, port=8080)
