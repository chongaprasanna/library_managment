from flask import Flask, render_template, request
import smtplib

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/send", methods=["POST"])
def send_reminder():
    sender = "chongaprasanna33@gmail.com"
    password = "ayxc eawt dhii jyya"

    reminder_title = request.form["rname"]
    reminder_message = request.form["rmsg"]
    receiver_email = request.form["remail"]

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(sender, password)

    message = f"Subject: {reminder_title}\n\n{reminder_message}"
    server.sendmail(sender, receiver_email, message)

    server.quit()
    return "Reminder sent successfully!"

if __name__ == "__main__":
    app.run(debug=True)
