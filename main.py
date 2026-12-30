# pip install twilio
from twilio.rest import Client

# Your Twilio credentials from https://www.twilio.com/console
ACCOUNT_SID = "ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
AUTH_TOKEN  = "your_auth_token"

client = Client(ACCOUNT_SID, AUTH_TOKEN)

def spoof_call(to_number, from_number, message):
    """
    to_number   : the number you want to call (E.164, e.g. '+15551234567')
    from_number : the caller ID you want to display (must be a Twilio number
                  or a number verified in your Twilio account)
    message     : what the robotic voice says when they pick up
    """
    call = client.calls.create(
        to=to_number,
        from_=from_number,
        twiml=f"<Response><Say voice='alice'>{message}</Say></Response>"
    )
    print("Call SID:", call.sid)
    return call.sid

if __name__ == "__main__":
    spoof_call(
        to_number   = "+15551234567",   # victim
        from_number = "+15559990000",   # caller ID to display
        message     = "This is a test call from the spoofer."
    )
