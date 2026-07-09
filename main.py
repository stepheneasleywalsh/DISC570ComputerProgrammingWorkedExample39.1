import smtplib
from email.message import EmailMessage

def send_email(to_address: str, message):
    # Replace with your details #################
    GMAIL_ADDRESS = "YOUR EMAIL "               #
    APP_PASSWORD = "YOUR APP PASSWORD"          #
    #############################################
    msg = EmailMessage()
    msg["From"] = GMAIL_ADDRESS
    msg["To"] = to_address
    msg["Subject"] = "From Python"
    msg.set_content(message)
    with smtplib.SMTP("smtp.gmail.com", 587) as smtp:
        smtp.ehlo()
        smtp.starttls()
        smtp.login(GMAIL_ADDRESS, APP_PASSWORD)
        smtp.send_message(msg)

# Sends email function send_email("example@email.com", "hello world")

