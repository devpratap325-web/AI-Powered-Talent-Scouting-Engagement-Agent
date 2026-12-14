import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

BASE_DIR = Path(__file__).resolve().parent.parent
ENV_PATHS = [BASE_DIR / ".env", Path(__file__).resolve().parent / ".env"]

for env_path in ENV_PATHS:
    load_dotenv(dotenv_path=env_path, override=False)

MODEL_NAME = os.getenv("GROQ_MODEL_NAME", "openai/gpt-oss-20b")


def get_groq_client():
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY is not set. Add it to the project root .env or backend2/.env file."
        )
    return Groq(api_key=api_key)