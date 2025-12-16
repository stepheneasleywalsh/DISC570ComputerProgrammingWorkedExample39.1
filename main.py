import smtplib
from email.message import EmailMessage

# Replace with your details
GMAIL_ADDRESS = "I AM NOT SHARING THIS ! :) "
APP_PASSWORD = "I AM NOT SHARING THIS ! :)"

def send_hello_world(to_address: str):
    msg = EmailMessage()
    msg["From"] = GMAIL_ADDRESS
    msg["To"] = to_address
    msg["Subject"] = "Hello World"
    msg.set_content("Hello World from Python via Gmail SMTP.")

    # Gmail SMTP with STARTTLS
    with smtplib.SMTP("smtp.gmail.com", 587) as smtp:
        smtp.ehlo()
        smtp.starttls()
        smtp.login(GMAIL_ADDRESS, APP_PASSWORD)
        smtp.send_message(msg)

send_hello_world("stephen.easley-walsh@studygroup.com")