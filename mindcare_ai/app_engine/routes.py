from flask import Blueprint, render_template, request, redirect, url_for, flash
from datetime import datetime
import os
import google.generativeai as genai
from dotenv import load_dotenv

app_routes = Blueprint('app_routes', __name__)

# Load environment variables
load_dotenv()

# Configure Gemini
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
model = genai.GenerativeModel("models/gemini-pro")

# Mood log file
LOG_FILE = os.path.join('logs_trail','mood_history.log')


@app_routes.route('/')
def home():
    return render_template('home.html')


@app_routes.route('/mood', methods=['GET', 'POST'])
def mood():
    if request.method == 'POST':
        mood = request.form.get("mood")
        note = request.form.get("note", "")
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        if not mood:
            flash("Please select your mood.")
            return redirect(url_for('app_routes.mood'))

        # Save mood to file
        with open(LOG_FILE, 'a') as f:
            f.write(f"{timestamp} | Mood: {mood} | Note: {note}\n")

        # Prepare prompt for Gemini
        prompt = f"The user is feeling {mood}. They also shared: {note}. Please give a caring, friendly message as an emotional friend."

        try:
            response = model.generate_content(prompt)
            message = response.text.strip()
        except Exception as e:
            message = "⚠️ Sorry, something went wrong with the AI response."

        return render_template("chat.html", mood=mood, note=note, message=message)

    return render_template("chat.html")
