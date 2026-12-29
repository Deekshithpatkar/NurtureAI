# NurtureAI --- Step-by-Step Progress Log

This file records every step we build, a simple explanation of what each file/code does, and any mistakes or fixes along the way. It is updated and pushed to GitHub after every step.

> For the overall project plan and rules, see [README.md](README.md).

---

## Step 0.1 --- Initialize the repository and local config files

**Status:** Done (pushed in commit `2be5783`)

**What we did:**

- Read `README.md` to confirm the plan and rules (one small step at a time).
- Created `.env` (stored **only** on this computer, never pushed to GitHub) with `APP_ENV`, `GEMINI_API_KEY`, and `DATABASE_URL`.
- Created `.env.example` with safe placeholder values so others know which environment variables are needed without exposing real secrets.
- Created `.gitignore` to keep `.env`, `.venv/`, Python cache files, test caches, and editor/OS files out of GitHub.
- Created `requirements.txt` as a starter file (packages will be added one step at a time as we need them).
- Initialized Git locally on branch `main` and connected it to `https://github.com/Deekshithpatkar/NurtureAI.git`.
- Verified `.env` is ignored by Git and no secrets were staged.
- Committed and pushed the initial files (including the 6 architecture PNG diagrams already in the folder).

**Files added:**

- `.env` (local only --- ignored by Git)
- `.env.example`
- `.gitignore`
- `requirements.txt`

**Simple explanation for beginners:**

- `.env` holds private keys and passwords. Never push it to GitHub.
- `.env.example` is the safe template version you *do* push to GitHub.
- `.gitignore` tells Git which files to skip when committing.
- `requirements.txt` lists the Python packages needed to run the project.

**Mistakes / issues noticed:**

1. *Database name spelling:* `DATABASE_URL` uses `NutureAI` instead of `NurtureAI`. Kept as-is in `.env` for now; we will double-check the actual database name in PostgreSQL during Phase 1.
2. *Sandbox network block:* The first `git ls-remote` failed inside the sandbox (HTTP 403), so it was re-run with network access and succeeded.
3. *Credential reminder:* Because the API key and database password were pasted in chat, consider rotating them later.

---

## Mistake & Fix --- Moved progress log out of `README.md`

**Status:** Fixed

**What went wrong:**

In Step 0.1, the progress log was added inside the existing `README.md` instead of creating a new separate Markdown file.

**How we fixed it:**

- Restored `README.md` back to its original content.
- Created this new file (`PROGRESS_LOG.md`) to hold all future step-by-step explanations and mistake logs.
- Committed and pushed this correction to GitHub.

---

## Step 0.2 --- Virtual environment and minimal FastAPI `/health` app

**Status:** Done

**What we did:**

- Created the `backend/` and `backend/app/` folders.
- Created a Python virtual environment at `backend/.venv` (Python 3.14.5).
- Installed only the two packages needed right now: `fastapi==0.170.1` and `uvicorn==0.58.0`.
- Recorded those packages in `requirements.txt`.
- Created `backend/app/main.py` with a single `/health` endpoint.
- Started the server with Uvicorn, requested `http://127.0.0.1:8000/health`, and confirmed it returned `200 OK` with `{"status":"ok"}`.
- Stopped the test server cleanly.

**Files added or updated:**

- `backend/app/main.py` (new)
- `requirements.txt` (added `fastapi==0.170.1` and `uvicorn==0.58.0`)
- `PROGRESS_LOG.md` (this entry)
- `backend/.venv/` (local only --- ignored by Git)

**Simple explanation for beginners:**

- **Virtual environment (`.venv`):** An isolated folder for this project's Python packages so they don't clash with other projects on your computer.
- **`fastapi`:** The Python framework we use to build API endpoints.
- **`uvicorn`:** The server that runs our FastAPI app so a browser or client can call it.
- **`backend/app/main.py`:**
  - `from fastapi import FastAPI` imports the framework.
  - `app = FastAPI(title="NurtureAI")` creates the web app.
  - `@app.get("/health")` tells FastAPI: when someone sends a GET request to `/health`, run `health_check()`.
  - `return {"status": "ok"}` sends back a simple JSON message showing the server is alive.

**How to run it yourself (PowerShell):**

```powershell
cd D:\NurtureAI\backend
.\.venv\Scripts\Activate.ps1
uvicorn app.main:app --reload
```

Then open `http://127.0.0.1:8000/health` in your browser (or `http://127.0.0.1:8000/docs` for the automatic FastAPI docs page).

**Mistakes / issues noticed:**

- *Sandbox network block during `pip install`:* The first `pip install fastapi uvicorn` failed inside the sandbox because PyPI access is blocked there. Re-running with network access succeeded cleanly.

---

## Step 0.3 --- Basic automated test for `/health`

**Status:** Done (Phase 0 complete!)

**What we did:**

- Installed `pytest==9.2.0` and `httpx==0.29.0` inside `backend/.venv`.
- Updated `requirements.txt` with those two packages.
- Created `backend/tests/test_health.py` to automatically test `GET /health`.
- Ran `python -m pytest -v` from `backend/` and got `1 passed, 1 warning in 0.66s`.

**Files added or updated:**

- `backend/tests/test_health.py` (new)
- `requirements.txt` (added `pytest==9.2.0` and `httpx==0.29.0`)
- `PROGRESS_LOG.md` (this entry)

**Simple explanation for beginners:**

- **`pytest`:** A tool that runs Python tests automatically so you don't have to manually open the browser after every change.
- **`TestClient` (uses `httpx`):** Pretends to be a web client and calls your FastAPI endpoints *without* needing to start Uvicorn separately.
- **`assert`:** Checks that something is true. If `status_code` is not `200` or the JSON is not `{"status": "ok"}`, the test fails loudly so you catch bugs early.

**How to run tests yourself (PowerShell):**

```powershell
cd D:\NurtureAI\backend
.\.venv\Scripts\python.exe -m pytest -v
```

*(Using `python -m pytest` makes sure Python can find the `app` folder cleanly.)*

**Mistakes / issues noticed:**

- *Command typo:* The first test command had an accidental space (`.\ .venv\Scripts\python.exe`) and failed with `CommandNotFoundException`. Removed the space and re-ran successfully.
- *Deprecation warning:* Starlette printed `StarletteDeprecationWarning: Using httpx with starlette.testclient is deprecated; install httpx2 instead.` The test still passes; we can switch to `httpx2` later if needed.

---

## Phase 1 --- Step 1.1: Confirm local PostgreSQL connectivity

**Status:** Done

**What we did:**

- Installed `python-dotenv==1.2.5` and `pg8000==1.31.8` inside `backend/.venv`.
- Updated `requirements.txt` with those two packages.
- Created a tiny script `backend/check_db.py` that reads `DATABASE_URL` from `.env`, connects to PostgreSQL using `pg8000`, and prints the connected database name and PostgreSQL version (without printing the password).
- Caught and fixed the database name typo (`NutureAI` → `NurtureAI`) in both `.env` and `.env.example`.
- Re-ran `backend/check_db.py` and verified it connected to **`NurtureAI`** on **PostgreSQL 18.4**.

**Files added or updated:**

- `backend/check_db.py` (new)
- `requirements.txt` (added `python-dotenv==1.2.5` and `pg8000==1.31.8`)
- `.env.example` (fixed `NutureAI` → `NurtureAI`)
- `.env` (local only, ignored by Git --- fixed `NutureAI` → `NurtureAI`)
- `PROGRESS_LOG.md` (this entry)

**Simple explanation for beginners:**

- **`python-dotenv`:** Reads the key/value pairs inside your `.env` file so your Python code can use them with `os.getenv("DATABASE_URL")` without hardcoding passwords in code.
- **`pg8000`:** A pure-Python PostgreSQL driver (lets Python talk to PostgreSQL).
- **`urlparse` and `unquote`:** Splits the connection URL into host, port, username, password, and database name, and converts `%40` back into `@` for the password.
- **`SELECT current_database(), version();`:** A harmless read-only SQL query to prove the connection actually works.

**How to run it yourself (PowerShell):**

```powershell
D:\NurtureAI\backend\.venv\Scripts\python.exe D:\NurtureAI\backend\check_db.py
```

**Mistakes / issues noticed & fixed:**

- *Database name typo (`3D000`):* The first run failed with `pg8000.exceptions.DatabaseError: database "NutureAI" does not exist`. Checking `pg_database` showed the real database is named `NurtureAI` (with the `r`). Fixed both `.env` and `.env.example` and re-ran successfully.

---

## Phase 1 --- Step 1.2: Add app config (`config.py`) and SQLAlchemy database setup

**Status:** Done

**What we did:**

- Installed `sqlalchemy==2.1.10` inside `backend/.venv` and added it to `requirements.txt`.
- Created `backend/app/config.py` to load `APP_ENV` and `DATABASE_URL` from the root `.env` file.
- Created `backend/app/database.py` with a SQLAlchemy engine, `SessionLocal`, and a `get_db()` helper.
- Added a `GET /health/db` endpoint in `backend/app/main.py` that runs `SELECT 1` against PostgreSQL.
- Added `test_database_health_check()` in `backend/tests/test_health.py`.
- Ran `python -m pytest -v` and got `2 passed, 1 warning in 1.31s`.

**Files added or updated:**

- `backend/app/config.py` (new)
- `backend/app/database.py` (new)
- `backend/app/main.py` (added `GET /health/db`)
- `backend/tests/test_health.py` (added `test_database_health_check`)
- `requirements.txt` (added `sqlalchemy==2.1.10`)
- `PROGRESS_LOG.md` (this entry)

**Simple explanation for beginners:**

- **`config.py`:** Keeps settings in one place instead of calling `load_dotenv()` in every file.
- **SQLAlchemy `engine`:** Manages the connection pool to PostgreSQL. `pool_pre_ping=True` checks a connection is still alive before using it.
- **`SessionLocal` & `get_db()`:** Gives each API request its own database session and always closes it cleanly in `finally`.
- **`Depends(get_db)`:** FastAPI automatically calls `get_db()` when `/health/db` is requested and passes the session in as `db`.
- **`SELECT 1`:** The simplest possible SQL query to confirm the database is responding.

**Mistakes / issues noticed:**

- No new errors in this step. The same Starlette `httpx2` deprecation warning appeared in `pytest` (both tests passed).

---

## Next step

**Phase 1 --- Step 1.3: Add Alembic and create the first database migration.**

Install `alembic`, configure it to use `DATABASE_URL` from `app.config`, add one tiny test table model (or health/note table), generate and apply the first migration, and verify reading/writing a record works.
