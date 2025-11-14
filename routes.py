from flask import Flask
from supabase import create_client
from dotenv import load_dotenv
import os

load_dotenv()  # Load .env file

def create_app():
    app = Flask(__name__)

    url = os.getenv("SUPABASE_URL")
    key = os.getenv("SUPABASE_KEY")
    supabase = create_client(url, key)

    # simpen client supabase ke config Flask
    app.config["SUPABASE"] = supabase

    # register route
    from .routes import api_bp
    app.register_blueprint(api_bp)

    return app