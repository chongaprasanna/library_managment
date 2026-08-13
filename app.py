from flask import Flask, render_template, request
import sqlite3
import smtplib
import os
from dotenv import load_dotenv
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

load_dotenv()

app = Flask(__name__)


# ---------- DATABASE ----------
def get_db():
    conn = sqlite3.connect("library.db")
    conn.row_factory = sqlite3.Row
    return conn


def create_table():
    conn = get_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS persons (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        )
    """)

    conn.commit()
    conn.close()


# ---------- HOME ----------
@app.route("/")
def home():

    conn = get_db()
    persons = conn.execute(
        "SELECT * FROM persons"
    ).fetchall()
    conn.close()

    return render_template(
        "index.html",
        persons=persons
    )


# ---------- ADD PERSON ----------
@app.route("/add", methods=["POST"])
def add_person():

    name = request.form.get("name")
    email = request.form.get("email")

    if not name or not email:
        return "Please enter name and email."

    try:

        conn = get_db()

        conn.execute(
            "INSERT INTO persons (name, email) VALUES (?, ?)",
            (name, email)
        )

        conn.commit()
        conn.close()

        return f"Person {name} added successfully!"

    except sqlite3.IntegrityError:

        return "This email is already added."


# ---------- SEND REMINDER ----------
@app.route("/send", methods=["POST"])
def send_reminder():

    reminder_title = request.form.get("rname")
    reminder_message = request.form.get("rmsg")
    receiver_email = request.form.get("remail")

    sender_email = os.getenv("EMAIL")
    sender_password = os.getenv("EMAIL_PASSWORD")

    if not sender_email or not sender_password:
        return "Email credentials are missing."

    try:

        msg = MIMEMultipart()

        msg["From"] = sender_email
        msg["To"] = receiver_email
        msg["Subject"] = reminder_title

        msg.attach(
            MIMEText(reminder_message, "plain")
        )

        server = smtplib.SMTP(
            "smtp.gmail.com",
            587
        )

        server.starttls()

        server.login(
            sender_email,
            sender_password
        )

        server.sendmail(
            sender_email,
            receiver_email,
            msg.as_string()
        )

        server.quit()

        return "Reminder sent successfully!"

    except Exception as e:

        return f"Error sending email: {e}"


# ---------- START ----------
if __name__ == "__main__":

    create_table()

    app.run(debug=True)
    