from twilio.rest import Client

# Your Twilio credentials
account_sid = 'your_account_sid'
auth_token = 'your_auth_token'
twilio_number = '+1234567890'

# Create client
client = Client(account_sid, auth_token)

# Send SMS
message = client.messages.create(
    body="Hello from Python!",
    from_='twilio_number',   # Your Twilio number
    to='+917019612484'     # Receiver's number (with country code)
)

print(f"Message sent! SID: {message.sid}")