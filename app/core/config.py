import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "models/gemini-flash-latest")

if not GEMINI_API_KEY:
    raise RuntimeError("GEMINI_API_KEY is missing")

print("Using Gemini model:", GEMINI_MODEL)
