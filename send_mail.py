import smtplib, ssl
import os

def sends_emails(message):
    host = "smtp.gmail.com"
    port = 465


    username = "alvinamana@gmail.com"
    password = os.getenv("PASSWORD")

    reciever = "alvinamanas@outlook.com"


    context = ssl.create_default_context()
    with smtplib.SMTP_SSL(host, port, context=context) as server:
        server.login(username, password)
        server.sendmail(username, reciever, message)

