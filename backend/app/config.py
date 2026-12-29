import os
from pathlib import Path

from dotenv import load_dotenv

# Load variables from the root .env file
load_dotenv(Path(__file__).resolve().parent.parent.parent / ".env")

APP_ENV = os.getenv("APP_ENV", "development")
DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL is missing in .env")
