import os
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
from dotenv import load_dotenv
load_dotenv()
from flask import Flask
import os


def create_app():
    app = Flask(__name__, template_folder='../templates_ui')  # 👈 tell Flask where to look

    app.secret_key = "mindcare_ai-secret"

    from app_engine.routes import app_routes
    app.register_blueprint(app_routes)

    return app
