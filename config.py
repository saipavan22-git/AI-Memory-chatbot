import os
import sys
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    print("\nError: Groq API key not found.")
    print("Create a .env file and add:")
    print("GROQ_API_KEY=your_groq_api_key")
    sys.exit(1)

MODEL_NAME = "llama-3.3-70b-versatile"