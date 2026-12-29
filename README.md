# NurtureAI --- Pregnancy Companion AI

An AI-powered pregnancy companion designed to support users with
pregnancy-related education, conversational and emotional support,
pregnancy journey tracking, and reminders---from early pregnancy through
delivery and the postpartum period.

> **Development principle:** Build one small, verifiable feature at a
> time. Run it, inspect the result, fix problems, and only then move to
> the next step. Do not generate the entire application in one pass.

------------------------------------------------------------------------

## Table of contents

-   [Project vision](#project-vision)
-   [Project goals](#project-goals)
-   [Scope and non-goals](#scope-and-non-goals)
-   [Technology choices](#technology-choices)
-   [Architecture](#architecture)
-   [Main request flows](#main-request-flows)
-   [Repository structure](#repository-structure)
-   [Development roadmap](#development-roadmap)
-   [Step-by-step development rules](#step-by-step-development-rules)
-   [Git and GitHub workflow](#git-and-github-workflow)
-   [Local setup](#local-setup)
-   [Configuration and secrets](#configuration-and-secrets)
-   [Database approach](#database-approach)
-   [Testing strategy](#testing-strategy)
-   [Safety, privacy, and limitations](#safety-privacy-and-limitations)
-   [Definition of done](#definition-of-done)
-   [Current project status](#current-project-status)

------------------------------------------------------------------------

## Project vision

NurtureAI is intended to be a supportive digital companion, not simply a
question-answering chatbot.

Different people may use it in different ways:

-   A visitor may use it for a short time to ask a pregnancy-related
    question.
-   A registered user may use it over several months and choose to
    maintain a pregnancy profile.
-   A long-term user may use pregnancy-stage information, conversation
    continuity, appointments, and reminders.
-   A user may continue using selected features during the postpartum
    period.

The application should not require a person to create a detailed profile
before asking a general educational question. Personalization and
long-term memory must be optional and consent-based.

## Project goals

The project will be developed to demonstrate both AI engineering and
backend/system-design skills.

### User-facing capabilities

1.  **Pregnancy Q&A** --- answer educational questions using a curated,
    traceable knowledge base.
2.  **Conversational support** --- provide respectful, empathetic,
    non-judgmental conversation.
3.  **Pregnancy profile** --- optionally store user-provided pregnancy
    dates and preferences.
4.  **Pregnancy journey** --- show an estimated pregnancy stage and
    relevant educational milestones.
5.  **Memory and continuity** --- use relevant, consented information
    across conversations.
6.  **Reminders** --- create and manage appointments and other
    user-requested reminders.
7.  **Postpartum information** --- support relevant educational and
    reminder workflows after delivery.
8.  **Safety handling** --- recognize situations that require
    professional or emergency care and avoid unsupported medical advice.

### Engineering goals

-   A modular monolith with clear module boundaries.
-   A small, maintainable FastAPI backend.
-   PostgreSQL as the primary database.
-   Gemini API integration through server-side code.
-   A retrieval-augmented generation (RAG) pipeline using approved
    sources.
-   Explicit, restricted agent tools for actions such as creating
    reminders.
-   Automated tests and repeatable evaluation.
-   Incremental introduction of caching, background jobs, load testing,
    and observability.
-   Containerization and deployment only when the application is ready
    for them.

------------------------------------------------------------------------

## Scope and non-goals

### In scope

-   Educational pregnancy information, grounded in reviewed sources.
-   User-controlled profile and memory.
-   Pregnancy timeline calculations based on user-provided or clinically
    confirmed dates.
-   Reminders and appointment records.
-   AI-assisted conversation with safety checks.
-   Backend reliability, testing, and measured performance improvements.

### Not in the initial scope

-   Diagnosing medical conditions.
-   Prescribing medication or recommending changes to prescribed
    treatment.
-   Replacing an obstetrician, midwife, emergency service, or
    mental-health professional.
-   Predicting pregnancy outcomes.
-   Building a mobile application.
-   Deploying microservices before there is a demonstrated need.
-   Fine-tuning an LLM at the start.
-   Adding Kubernetes, sharding, or other infrastructure merely for
    technology-list value.

The first release is a development prototype. It must not be presented
as a clinically validated medical device or used as a substitute for
professional care.

------------------------------------------------------------------------

## Technology choices

  -----------------------------------------------------------------------
  Area                    Initial choice          Reason
  ----------------------- ----------------------- -----------------------
  Language                Python                  Main application
                                                  language

  Backend                 FastAPI                 Lightweight API
                                                  framework

  Data validation         Pydantic                Validate API inputs and
                                                  outputs

  Database                PostgreSQL              Primary relational
                                                  database

  ORM and migrations      SQLAlchemy + Alembic    Database access and
                                                  schema changes

  LLM                     Google Gemini API       Generate conversational
                                                  responses

  Embeddings / vector     To be selected during   Choose based on tested
  search                  the RAG phase           compatibility and
                                                  quality

  Frontend                Later                   Backend-first
                                                  development

  Tests                   Pytest                  Unit and integration
                                                  tests

  Version control         Git + GitHub            Track each verified
                                                  increment

  Local environment       Python virtual          Keep the initial setup
                          environment; Docker     simple
                          introduced when useful  
  -----------------------------------------------------------------------

### Technologies to introduce later

These are planned options, not requirements for the first commit:

-   **pgvector:** vector search within PostgreSQL for RAG.
-   **Redis:** caching and rate limiting when there is a measured need.
-   **RabbitMQ + Celery:** asynchronous notification and background
    processing.
-   **Nginx or a cloud load balancer:** distribute traffic across
    application instances.
-   **Docker Compose:** run multiple local services consistently.
-   **OpenTelemetry, Prometheus, and Grafana:** tracing, metrics, and
    dashboards.
-   **AWS:** deployment and managed infrastructure.
-   **Kubernetes:** only after containerized deployment and scaling
    needs are understood.

Do not install or configure all planned technologies at project
initialization.

------------------------------------------------------------------------

## Architecture

### Architectural style: modular monolith

The backend will initially be one FastAPI application. Internally, its
code will be separated into modules with clear responsibilities.

This approach keeps development and deployment straightforward while
allowing individual modules to be extracted into services later if real
scale or operational requirements justify it.

``` mermaid
flowchart TD
    USER["User"] --> API["FastAPI application"]
    API --> AUTH["Authentication and user module"]
    API --> CHAT["Conversation module"]
    CHAT --> SAFETY["Safety checks"]
    SAFETY --> AI["AI orchestration"]
    AI --> RAG["Knowledge retrieval module"]
    AI --> MEMORY["Memory module"]
    AI --> PREG["Pregnancy lifecycle module"]
    AI --> TOOLS["Restricted agent tools"]
    RAG --> DB[("PostgreSQL")]
    MEMORY --> DB
    PREG --> DB
    TOOLS --> DB
    CHAT --> GEMINI["Gemini API"]
    AI --> GEMINI
    TOOLS -. "Later: background jobs" .-> QUEUE["Message broker / workers"]
    QUEUE -. "Later: notifications" .-> NOTIFY["Email / push provider"]
```

The diagram shows the intended logical architecture. It does not mean
every box will be a separate deployable service. Initially, these
modules live in the same backend process.

### Module responsibilities

  -----------------------------------------------------------------------
  Module                              Responsibility
  ----------------------------------- -----------------------------------
  `auth`                              Registration, login,
                                      authentication, and authorization

  `users`                             User settings, preferences, and
                                      consent

  `conversations`                     Chat sessions, messages, and
                                      conversation history

  `pregnancy`                         Pregnancy profile, date
                                      calculations, stages, and
                                      milestones

  `rag`                               Document ingestion, chunking,
                                      embeddings, retrieval, and
                                      citations

  `memory`                            Consent-based user facts and
                                      conversation summaries

  `agent`                             LLM orchestration and a restricted
                                      tool registry

  `reminders`                         Reminder creation, updates,
                                      cancellation, and due-date handling

  `notifications`                     Delivery integrations and delivery
                                      status

  `safety`                            Safety rules, escalation paths, and
                                      safety-related tests
  -----------------------------------------------------------------------

Modules should communicate through explicit functions or service
interfaces. Avoid circular imports and avoid allowing one module to
reach into another module's private implementation.

### Important design boundary

The LLM may propose an action, but it must not directly access the
database or execute arbitrary code. The backend validates the user,
permissions, arguments, date/time, and confirmation requirements before
performing an action.

------------------------------------------------------------------------

## Main request flows

### 1. Pregnancy question and RAG response

The basic chatbot will first be implemented with Gemini. RAG will be
added in a later, separately tested step.

``` mermaid
flowchart TD
    A["User asks a question"] --> B["FastAPI validates request"]
    B --> C["Safety checks"]
    C --> D["Retrieve relevant approved sources"]
    D --> E["Build limited prompt context"]
    E --> F["Gemini API"]
    F --> G["Validate and format response"]
    G --> H["Return answer and source references"]
```

If relevant evidence is unavailable or insufficient, the system should
say so and direct the user to a qualified healthcare professional where
appropriate. It must not invent a source or present an unsupported
answer as established medical guidance.

### 2. Reminder creation

Reminder creation is a backend action, not just text generated by the
LLM.

``` mermaid
sequenceDiagram
    participant U as User
    participant API as FastAPI
    participant AI as AI / tool selection
    participant DB as PostgreSQL
    U->>API: Request a reminder
    API->>AI: Identify reminder intent and fields
    AI-->>API: Structured proposed action
    API->>API: Validate fields and authorization
    API-->>U: Ask for missing details or confirmation
    U->>API: Confirm
    API->>DB: Save reminder
    DB-->>API: Commit result
    API-->>U: Confirm saved reminder
```

Background scheduling and notification delivery will be introduced
later. The application must not claim that a reminder was saved unless
the database confirms the transaction.

### 3. Later background notification flow

``` mermaid
flowchart TD
    A["Reminder stored in PostgreSQL"] --> B["Scheduler finds due reminder"]
    B --> C["Create durable job / outbox event"]
    C --> D["Publish job to message broker"]
    D --> E["Notification worker"]
    E --> F["Notification provider"]
    F --> G["Record delivery result"]
    E -. "Retry on transient failure" .-> H["Retry / dead-letter handling"]
```

This flow is a later milestone. The first reminder implementation should
be small and testable before adding a broker.

------------------------------------------------------------------------

## Repository structure

The repository will grow gradually. This is the **target structure**,
not a request to create every file immediately.

``` text
nurture-ai/
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── api/
│   │   │   └── v1/
│   │   │
│   │   ├── modules/
│   │   │   ├── auth/
│   │   │   ├── users/
│   │   │   ├── conversations/
│   │   │   ├── pregnancy/
│   │   │   ├── rag/
│   │   │   ├── memory/
│   │   │   ├── agent/
│   │   │   ├── reminders/
│   │   │   ├── notifications/
│   │   │   └── safety/
│   │   │
│   │   ├── infrastructure/
│   │   │   ├── database/
│   │   │   ├── llm/
│   │   │   ├── cache/
│   │   │   ├── messaging/
│   │   │   └── observability/
│   │   │
│   │   └── common/
│   │
│   ├── migrations/
│   ├── tests/
│   ├── alembic.ini
│   └── requirements.txt
│
├── evaluation/
│   ├── datasets/
│   ├── rag/
│   ├── safety/
│   ├── agent/
│   └── reports/
│
├── frontend/                 # Added in a later phase
│
├── infrastructure/            # Added as deployment needs arise
│   ├── docker/
│   ├── monitoring/
│   └── deployment/
│
├── docs/
│   ├── architecture/
│   ├── decisions/
│   └── development-log/
│
├── .env.example
├── .gitignore
├── README.md
└── docker-compose.yml         # Added when needed
```

### Expected module pattern

A module should contain only the files it needs. For example, a small
module might look like:

``` text
pregnancy/
├── router.py       # HTTP endpoints
├── schemas.py      # Pydantic request/response models
├── service.py      # Business logic
└── models.py       # Database models, if owned by this module
```

Do not create empty placeholder files for every possible future feature.
Add files when a verified development step needs them.

------------------------------------------------------------------------

## Development roadmap

Work through the phases in order. Each numbered step is a separate
implementation checkpoint.

**A step is not complete just because code was generated.** It is
complete only after the application is run, the relevant test or manual
check passes, and the change is committed and pushed to GitHub.

### Phase 0 --- Project foundation

1.  Create the GitHub repository.
2.  Add this README and a suitable `.gitignore`.
3.  Create the backend directory and Python virtual environment.
4.  Add the smallest FastAPI application.
5.  Run the application and verify its health endpoint.
6.  Add a basic test and run it.
7.  Commit and push the verified foundation.

**Exit condition:** FastAPI starts locally and its test passes.

### Phase 1 --- PostgreSQL and backend structure

1.  Confirm local PostgreSQL connectivity.
2.  Add configuration using environment variables.
3.  Connect FastAPI to PostgreSQL.
4.  Add SQLAlchemy.
5.  Add Alembic.
6.  Create the first small database migration.
7.  Verify that the application can read/write a test record.
8.  Run tests and push the verified change.

**Exit condition:** Database connection and migration work reliably.

### Phase 2 --- User and pregnancy profile

1.  Create the minimum user model.
2.  Implement registration and authentication.
3.  Add authorization checks.
4.  Create the optional pregnancy profile.
5.  Add validated date and status fields.
6.  Implement pregnancy-stage calculation with tests.
7.  Verify that one user cannot access another user's records.
8.  Push after successful verification.

**Exit condition:** A user can securely manage their own profile.

### Phase 3 --- Basic Gemini chatbot

1.  Add the Gemini API key to local environment configuration.
2.  Create a small LLM client module.
3.  Send one user message to Gemini.
4.  Validate and return the response.
5.  Add a clear timeout and error response.
6.  Store conversations and messages.
7.  Add basic conversation context.
8.  Test normal responses and provider failures.
9.  Push the verified implementation.

**Exit condition:** A user can exchange messages and retrieve their own
chat history.

### Phase 4 --- Pregnancy knowledge and RAG

1.  Identify authoritative sources and review their usage permissions.
2.  Collect a small initial document set.
3.  Extract and clean document text.
4.  Implement chunking.
5.  Select and test an embedding model.
6.  Enable pgvector.
7.  Store document and chunk metadata.
8.  Implement retrieval.
9.  Pass retrieved evidence to Gemini.
10. Return source references.
11. Build a small retrieval and answer evaluation set.
12. Push the verified implementation.

**Exit condition:** Answers can be traced to relevant approved sources,
and insufficient retrieval is handled safely.

### Phase 5 --- Conversation memory

1.  Store conversation messages.
2.  Define which user facts may be remembered.
3.  Obtain consent before persistent personalization.
4.  Implement structured memory storage.
5.  Retrieve relevant memory for a conversation.
6.  Allow correction and deletion.
7.  Test cross-user isolation and stale-memory handling.
8.  Push the verified implementation.

**Exit condition:** Relevant user-approved information can be retrieved,
corrected, and deleted.

### Phase 6 --- Agent tools and reminders

1.  Define a small, restricted tool interface.
2.  Add a pregnancy-profile retrieval tool.
3.  Add a reminder creation tool.
4.  Validate tool arguments in the backend.
5.  Require confirmation for consequential actions.
6.  Add reminder read/update/cancel operations.
7.  Add idempotency protection.
8.  Add a basic scheduler.
9.  Test duplicate requests and invalid dates.
10. Push the verified implementation.

**Exit condition:** The agent can request an action, but the backend
controls and verifies execution.

### Phase 7 --- Safety and evaluation

1.  Define reviewed safety scenarios.
2.  Add deterministic checks for known high-risk patterns.
3.  Define escalation messages and fallback behaviour.
4.  Build tests for unsafe and ambiguous requests.
5.  Evaluate RAG retrieval and answer grounding.
6.  Evaluate agent tool selection and execution.
7.  Evaluate memory correctness.
8.  Add regression tests.
9.  Push the verified implementation.

**Exit condition:** The system has repeatable tests for important safety
and AI behaviours. Clinical review is still required before real-world
health use.

### Phase 8 --- Distributed systems and performance

Add these only after the basic application works.

1.  Measure baseline API and database performance.
2.  Add Redis for a specific measured caching or rate-limiting need.
3.  Introduce a background worker.
4.  Add RabbitMQ when asynchronous job volume or reliability needs
    justify it.
5.  Add durable job publishing and idempotent consumers.
6.  Run multiple FastAPI instances.
7.  Add a load balancer.
8.  Run Locust tests.
9.  Optimize database queries based on measurements.
10. Document before/after results.

**Exit condition:** Performance and reliability changes are supported by
repeatable benchmark results.

### Phase 9 --- Frontend and deployment

1.  Design the basic chat interface.
2.  Connect it to the backend API.
3.  Add profile and reminder views.
4.  Add accessibility and responsive behaviour.
5.  Containerize the application.
6.  Add health checks and deployment configuration.
7.  Deploy a test environment.
8.  Add logs, metrics, and tracing.
9.  Consider Kubernetes only if it adds a demonstrable benefit.
10. Document deployment and operational procedures.

**Exit condition:** A test deployment works and can be monitored and
maintained.

------------------------------------------------------------------------

## Step-by-step development rules

These rules are mandatory for every development session, especially when
using an AI coding assistant such as Antigravity.

### Rule 1 --- One step at a time

-   Work only on the current numbered step.
-   Do not implement future phases early.
-   Do not generate the whole project in one prompt.
-   Do not add speculative abstractions or unused dependencies.
-   Keep code as small and readable as possible.

### Rule 2 --- Inspect before changing

Before editing code, inspect the existing repository and understand the
current implementation.

Do not overwrite working files or recreate existing functionality
without a reason.

### Rule 3 --- Explain the change

Before implementation, briefly state:

-   What is being built.
-   Why it is needed.
-   Which files will be created or changed.
-   Which command will verify it.

### Rule 4 --- Implement minimally

-   Prefer simple functions and clear module boundaries.
-   Avoid unnecessary classes, layers, wrappers, and design patterns.
-   Avoid duplicate code.
-   Do not add dependencies unless the current step requires them.
-   Do not silently change existing behaviour.

### Rule 5 --- Run and verify

After implementation:

1.  Run the application or relevant command.
2.  Run the relevant tests.
3.  Check the actual output.
4.  Fix errors before proceeding.
5.  Do not claim a test passed unless it was actually run and passed.

If verification fails, stop and fix the current step. Do not move
forward.

### Rule 6 --- Update GitHub after every verified step

After a step passes:

1.  Review `git status`.
2.  Inspect the diff.
3.  Check that no secrets or local files are included.
4.  Commit with a meaningful message.
5.  Push to the configured GitHub remote.
6.  Confirm the push succeeded.
7.  Update the project status in this README or the development log.

Do not commit broken or unverified work. Do not amend or rewrite
previous commits unless explicitly requested.

**GitHub access:** Antigravity may prepare and run Git commands in the
local repository. A successful push requires a configured Git remote and
valid GitHub authentication. If authentication or network access fails,
report the exact issue and stop; do not claim that GitHub was updated.

### Rule 7 --- Stop at the checkpoint

Once the current step is complete and pushed, stop and report:

-   What was implemented.
-   Files changed.
-   Commands executed.
-   Test results.
-   Commit hash.
-   Push result.
-   Any known limitations.
-   The next step, without implementing it.

Wait for approval before starting the next step.

------------------------------------------------------------------------

## Git and GitHub workflow

Use small commits that describe one verified change.

Example commit messages:

``` text
chore: initialize backend project
feat: add fastapi health endpoint
test: add health endpoint test
feat: configure postgres connection
feat: add initial database migration
feat: add user registration
feat: add pregnancy profile endpoint
```

A typical verified-step workflow:

``` bash
git status
git diff
git add <specific-files>
git commit -m "feat: add fastapi health endpoint"
git push origin main
```

Use the actual branch configured for the repository. Do not blindly add
every file with `git add .` before checking the diff.

Never commit:

-   `.env` files containing secrets.
-   Gemini API keys.
-   Database passwords.
-   Access tokens.
-   Local virtual environments.
-   Python cache files.
-   Local database data or dumps containing personal information.

------------------------------------------------------------------------

## Local setup

The first development environment will be backend-only.

### Prerequisites

Install these when the relevant step requires them:

-   Python (use a supported, stable version; Python 3.12 is a sensible
    starting point).
-   PostgreSQL.
-   Git.
-   A code editor / Antigravity.
-   A Google Gemini API key.

The frontend is intentionally postponed.

### Initial backend setup

From the repository root:

``` bash
mkdir backend
cd backend

python -m venv .venv
```

Activate the environment on Windows PowerShell:

``` powershell
.\.venv\Scripts\Activate.ps1
```

Install only the dependencies required by the current step. For the
initial FastAPI step, that may be:

``` bash
pip install fastapi uvicorn pytest
```

The exact dependencies should be recorded in the backend dependency file
after the initial application has been verified.

Run the application using the command appropriate to the implemented
entry point. For example, after `app/main.py` exists:

``` bash
uvicorn app.main:app --reload
```

The initial health endpoint should be checked locally before any
database or AI integration is added.

------------------------------------------------------------------------

## Configuration and secrets

Secrets must be stored outside source code.

A future `.env.example` may contain placeholders such as:

``` dotenv
APP_ENV=development

DATABASE_URL=postgresql+psycopg://USER:PASSWORD@localhost:5432/nurture_ai

GEMINI_API_KEY=replace_with_your_key
GEMINI_MODEL=replace_with_a_supported_model_id
```

Use a current Gemini model identifier supported by the API and SDK at
implementation time. Do not hardcode a model name throughout the
application.

The real `.env` file must be ignored by Git:

``` gitignore
.env
.env.*
!.env.example
.venv/
__pycache__/
.pytest_cache/
.mypy_cache/
.ruff_cache/
*.py[cod]
```

Do not paste API keys into source files, prompts that will be committed,
screenshots, logs, or test fixtures. If a key is accidentally exposed,
revoke and replace it.

------------------------------------------------------------------------

## Database approach

PostgreSQL is the primary source of truth for application data.

Initial data areas will include:

-   Users and consent records.
-   Pregnancy profiles and lifecycle events.
-   Conversations and messages.
-   User-approved memory.
-   Reminders and appointments.
-   Knowledge documents and chunks.
-   Safety and notification audit records where appropriate.

Use migrations for schema changes. Do not manually change a shared
database schema without recording the change.

### Data principles

-   Use UUID identifiers where appropriate.
-   Store timestamps consistently in UTC.
-   Retain the user's timezone for local scheduling.
-   Enforce user-level authorization in the backend.
-   Use indexes based on real query patterns.
-   Store only information that is needed.
-   Keep user-reported information distinct from clinically verified
    information.
-   Support correction, export, and deletion workflows.

pgvector will be introduced during the RAG phase, not necessarily in the
first database setup step.

------------------------------------------------------------------------

## Testing strategy

Every feature should have tests appropriate to its behaviour.

### Backend tests

-   Unit tests for business logic.
-   API tests for request and response behaviour.
-   Database integration tests.
-   Authorization and cross-user isolation tests.
-   Migration tests where appropriate.

### AI tests

-   Normal and ambiguous questions.
-   Insufficient or conflicting retrieved evidence.
-   Source attribution.
-   Unsafe medical requests.
-   Prompt injection attempts.
-   Memory corrections and deletion.
-   Tool argument validation.
-   Tool failures and duplicate actions.

### System tests

-   LLM timeout and provider outage.
-   Database connection failure.
-   Queue outage when background jobs are introduced.
-   Duplicate message delivery.
-   Concurrent requests.
-   Load and latency tests.

Use synthetic data for development and tests. AI-generated evaluation
labels must not be treated as clinical ground truth. Medical safety
scenarios and expected actions should be reviewed by qualified
professionals.

------------------------------------------------------------------------

## Safety, privacy, and limitations

NurtureAI is an educational and supportive prototype. It is not a
diagnostic system and does not replace qualified medical care.

The application must:

-   Avoid diagnosing conditions or prescribing treatment.
-   Avoid telling users to stop or change prescribed medication.
-   Identify potentially urgent symptoms and direct users to appropriate
    professional or emergency care.
-   Avoid false reassurance when symptoms may be serious.
-   Provide compassionate responses to emotional distress.
-   Use reviewed escalation pathways for self-harm or crisis-related
    messages.
-   Make the limits of AI-generated information clear.
-   Obtain consent for persistent personalization.
-   Protect sensitive information with access controls and appropriate
    security.
-   Provide a way to review, correct, and delete stored information.

Before real-world deployment, review applicable data-protection
obligations, medical-content governance, security requirements, and
clinical validation needs. Use qualified healthcare professionals to
review the knowledge base and safety behaviour.

------------------------------------------------------------------------

## Definition of done

A development step is complete only when all applicable conditions are
met:

-   [ ] The requested feature is implemented and limited to the current
    step.
-   [ ] Code is minimal and understandable.
-   [ ] The application starts or the relevant command executes.
-   [ ] Relevant tests pass.
-   [ ] Existing functionality has not regressed.
-   [ ] No secrets or sensitive data are included in the diff.
-   [ ] The Git diff has been reviewed.
-   [ ] A meaningful commit has been created.
-   [ ] The commit has been pushed successfully.
-   [ ] README or development log reflects the completed step.
-   [ ] The result and any limitations have been reported.

------------------------------------------------------------------------

## Current project status

**Project stage:** Phase 0 --- Project foundation (Step 0.1 complete).

  Area                            Status
  ------------------------------- ---------------------
  Project requirements            Defined
  Modular monolith architecture   Planned
  Repository setup (`.gitignore`, `.env.example`, `requirements.txt`) Done (Step 0.1)
  PostgreSQL                      Selected (not yet connected)
  Gemini API                      Selected (not yet connected)
  Backend                         Not yet implemented
  RAG                             Planned
  Memory                          Planned
  Agent tools                     Planned
  Reminders                       Planned
  Frontend                        Deferred
  Distributed systems             Later phases
  Deployment                      Later phases

### Immediate next step

**Step 0.2 --- Create Python virtual environment and minimal FastAPI app.**

Set up a virtual environment (`.venv`), install only the initial packages needed (`fastapi`, `uvicorn`, `pytest`), record them in `requirements.txt`, create the smallest FastAPI app with a `/health` endpoint, run it, and verify it works.

------------------------------------------------------------------------

## Step-by-step progress log

This section is updated after every step (and whenever a mistake happens and gets fixed) so it is easy to follow how the project was built from scratch.

### Step 0.1 --- Initialize the repository and local config files

**What we did:**

-   Read this `README.md` to confirm the plan and rules (one small step at a time).
-   Created `.env` (stored only on this computer, never uploaded to GitHub) with `APP_ENV`, `GEMINI_API_KEY`, and `DATABASE_URL`.
-   Created `.env.example` with safe placeholder values so others know which environment variables are needed without exposing real secrets.
-   Created `.gitignore` to keep `.env`, `.venv/`, Python cache files, test caches, and editor/OS files out of GitHub.
-   Created `requirements.txt` as a starter file (packages will be added one step at a time as we need them).
-   Initialized Git locally on branch `main` and connected it to `https://github.com/Deekshithpatkar/NurtureAI.git`.
-   Checked that `.env` is ignored by Git so no API key or database password is committed.
-   Committed and pushed the initial files (including the architecture diagrams already in the folder).

**Files added or updated:**

-   `.env` (local only --- ignored by Git)
-   `.env.example`
-   `.gitignore`
-   `requirements.txt`
-   `README.md` (updated status and added this log)

**Note for beginners:**

-   `.env` holds private keys/passwords. Never push it to GitHub.
-   `.env.example` is the safe template version you *do* push to GitHub.
-   `requirements.txt` lists Python packages needed to run the project.
-   Notice the database name in `DATABASE_URL` is `NutureAI` (we kept it exactly as provided; we will double-check the actual database name in PostgreSQL during Phase 1).

**Mistakes / issues noticed:**

-   *Typo check:* The user's `DATABASE_URL` used `NutureAI` instead of `NurtureAI`. Kept as-is in `.env` for now; we will verify it when connecting to PostgreSQL in Phase 1.
-   *GitHub remote check inside sandbox:* The first `git ls-remote` was blocked by the sandbox network policy (403), so it was re-run with network access and succeeded.
-   *Code security reminder:* Because the API key and database password were shared in chat, it is good practice to rotate them later.

------------------------------------------------------------------------

## Instructions for Antigravity

Use this README as the project development contract.

At the beginning of each task:

1.  Read this README and inspect the current repository.
2.  Identify the exact current step and its exit condition.
3.  Work only on that step.
4.  Explain the planned file changes and verification commands.
5.  Implement the smallest complete solution.
6.  Run the application and relevant tests.
7.  Fix failures before proceeding.
8.  Review the Git diff for unnecessary files, secrets, and unrelated
    changes.
9.  Commit and push only after successful verification.
10. Update the project status and report the result.
11. Stop and wait for approval before starting the next step.

If a requirement is unclear, ask one focused question rather than making
a large assumption. If a command fails, show the error and resolve it
before continuing.

**Do not build everything at once. Build one thing, run it, verify it,
update GitHub, and then move to the next thing.**
