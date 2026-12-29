import os
from pathlib import Path
from urllib.parse import unquote, urlparse

import pg8000.native
from dotenv import load_dotenv

# Load variables from the root .env file
load_dotenv(Path(__file__).resolve().parent.parent / ".env")

database_url = os.getenv("DATABASE_URL")
if not database_url:
    raise RuntimeError("DATABASE_URL is missing in .env")

parsed = urlparse(database_url)

conn = pg8000.native.Connection(
    user=unquote(parsed.username or ""),
    password=unquote(parsed.password or ""),
    host=parsed.hostname or "localhost",
    port=parsed.port or 5432,
    database=parsed.path.lstrip("/"),
)

try:
    row = conn.run("SELECT current_database(), version();")[0]
    print("Connected to database:", row[0])
    print("PostgreSQL version:", row[1])
finally:
    conn.close()
