from twilio.rest import Client
import os

def send_alert(message, number):
    try:
        client = Client(
            os.getenv("TWILIO_SID"),
            os.getenv("TWILIO_AUTH")
        )

        client.messages.create(
            body=message,
            from_=os.getenv("TWILIO_FROM"),
            to=number
        )

        print("SMS sent to", number)

    except Exception as exc:
        print("SMS failed (check Twilio setup):", exc)