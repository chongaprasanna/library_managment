from flask import Flask, render_template, request
import smtplib
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

people = []


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/add", methods=["POST"])
def add_person():
    name = request.form["name"]
    email = request.form["email"]

    people.append((name, email))

    print(f"Person added: {name} - {email}")

    return render_template("index.html")


@app.route("/send", methods=["POST"])
def send_reminder():

    sender = os.getenv("GMAIL_EMAIL")
    password = os.getenv("GMAIL_APP_PASSWORD")

    reminder_title = request.form["rname"]
    reminder_message = request.form["rmsg"]
    receiver_email = request.form["remail"]

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()

    server.login(sender, password)

    message = f"Subject: {reminder_title}\n\n{reminder_message}"

    server.sendmail(
        sender,
        receiver_email,
        message
    )

    server.quit()

    return "Reminder sent successfully!"


if __name__ == "__main__":
    app.run(debug=True)