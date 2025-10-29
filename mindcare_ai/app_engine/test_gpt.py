import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load the .env file
load_dotenv()

# Configure Gemini with your key
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# Use the correct full model name
model = genai.GenerativeModel("models/gemini-pro")

# Test prompt
response = model.generate_content("Hello Gemini, how are you feeling today?")

# Output
print("Gemini says:", response.text)
print("Loaded Key:", os.getenv("GOOGLE_API_KEY"))
