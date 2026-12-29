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

## Next step

**Step 0.2 --- Create Python virtual environment and minimal FastAPI app.**

Set up `.venv`, install `fastapi`, `uvicorn`, and `pytest`, record them in `requirements.txt`, build a tiny FastAPI app with a `/health` endpoint, run it, and verify it works.
