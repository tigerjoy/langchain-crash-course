import os

from dotenv import load_dotenv
from pydantic import SecretStr

load_dotenv()

API_KEY = SecretStr(os.getenv("OPENAI_API_KEY", ""))
BASE_URL = os.getenv("BASE_URL", "")
MODEL_NAME = os.getenv("MODEL_NAME", "")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")