import os
from dotenv import load_dotenv

# Load variables from .env file
load_dotenv(override=True)

# Centralized configurations
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    print("[WARNING]: GOOGLE_API_KEY is missing. Check your .env file setup!")
