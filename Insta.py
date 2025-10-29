from instagrapi import Client

# Instagram login credentials
username = "your_username"
password = "your_password"

# Message details
recipient_username = "recipient_username"  # Instagram username of the recipient
message_text = "Hello from Python! 🚀"

# Create an Instagram client instance
cl = Client()

# Login to Instagram
try:
    cl.login(username, password)
    print("Login successful!")

    # Get user ID of the recipient
    user_id = cl.user_id_from_username(recipient_username)

    # Send the message
    cl.direct_send(message_text, [user_id])
    print(f"Message sent to {recipient_username} successfully!")

except Exception as e:
    print(f"Error: {e}")

# Logout
cl.logout()
