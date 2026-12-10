# Smart Expense Tracker with DFA

A college-level full-stack web application that integrates personal expense & monthly budget tracking with **formal Deterministic Finite Automata (DFA)** implemented in Python.

Every financial input is validated deterministically character-by-character before database persistence, expense descriptions are automatically categorized in $O(n)$ single-pass time using a compiled multi-pattern DFA, and monthly budget health is modeled as a 5-state finite automaton with SQLite transition logging and an interactive **DFA Automata Lab**.

---

## Key Features

- **Formal Python DFA Engine (`M = (Q, Σ, δ, q₀, F)`)**:
  - `AmountDFA`: Validates strictly positive monetary strings up to 2 decimal places (rejects `0`, `0.00`, `05`, `12.`, `12.345`, `-10`).
  - `DateDFA`: Validates strict `YYYY-MM-DD` format (`1000`–`2999`, months `01`–`12`, days `01`–`31`) followed by Gregorian calendar bounds (`Feb 29`, `Apr 31`).
  - `DescriptionDFA`: Validates clean expense titles (`2`–`80` chars, alphanumeric boundaries, single separators).
  - `CategoryClassifierDFA`: Aho-Corasick prefix trie compiled into a total deterministic transition table (`1,338` states, `37` alphabet symbols) that auto-tags expenses across 9 categories in $O(n)$ single-pass time.
  - `BudgetStateDFA`: 5-state budget lifecycle automaton (`UNDER_BUDGET`, `MODERATE_SPEND`, `BUDGET_WARNING`, `OVER_BUDGET`, `CRITICAL_OVERSPEND`) recording every transition in SQLite.
- **Interactive DFA Automata Lab (`/dfa-lab`)**:
  - Inspect formal 5-tuples, complete transition tables $\delta(q, a)$, dynamic SVG state transition diagrams, and live step-by-step execution traces.
- **Expense & Budget Management**:
  - Full Add / Edit / Delete CRUD, search (with literal SQL wildcard escaping), category/payment filters, sorting, and RFC-4180 CSV export.
  - Monthly overall budget limits and per-category caps with real-time utilization bars.
- **Interactive Chart.js Analytics**:
  - Category breakdown Doughnut chart, Daily Spend & Cumulative Burn vs. Budget Line chart, and 6-Month Spending vs. Budget comparison Bar chart.
- **Authentication & Data Isolation**:
  - Salted password hashing (`Werkzeug`), `HttpOnly`/`SameSite=Lax` sessions, per-user SQLite isolation, multi-currency display (`USD`, `EUR`, `GBP`, `INR`, `CAD`, `AUD`), Light/Dark theme toggle, and a 1-click Demo Student profile (`alex@college.edu` / `student123`).

---

## Technology Stack

| Layer | Technology |
| :--- | :--- |
| **Frontend** | HTML5, CSS3 (Responsive Light/Dark Theme), Vanilla JavaScript, Chart.js 4.4.7, Custom SVG Renderer |
| **Backend** | Python 3.14, Flask 3.1.3, Werkzeug 3.1.9, Jinja2 3.1.6, python-dotenv 1.2.4 |
| **Database** | SQLite 3 (normalized schema with `PRAGMA foreign_keys = ON`, `CHECK` constraints, and indexes) |
| **DFA Core** | Pure Python formal `DFA` engine (`app/dfa/`) |

---

## Project Folder Structure

```text
expense/
├── run.py                          # Application entry point
├── config.py                       # Flask configuration classes (Development/Testing/Production)
├── requirements.txt                # Python dependencies
├── .env.example                    # Environment variables template
├── .gitignore
├── README.md
├── Documentation/                  # College submission report, diagrams, & viva Q&A
├── instance/                       # Runtime SQLite database (auto-created on first run)
├── app/
│   ├── __init__.py                 # Flask application factory (create_app)
│   ├── database/
│   │   ├── db.py                   # SQLite connection helper & schema initialization
│   │   ├── schema.sql              # Normalized SQLite DDL
│   │   └── seed.py                 # Default categories & demo student dataset
│   ├── dfa/
│   │   ├── engine.py               # Formal DFA 5-tuple engine & trace recorder
│   │   ├── validators.py           # AmountDFA, DateDFA, DescriptionDFA
│   │   ├── classifier.py           # CategoryClassifierDFA (Aho-Corasick total DFA)
│   │   └── budget_automaton.py     # BudgetStateDFA
│   ├── services/
│   │   ├── auth_service.py         # Registration, login, salted password hashing
│   │   ├── expense_service.py      # Expense CRUD, server-side DFA checks, CSV export
│   │   ├── budget_service.py       # Budget limits & BudgetStateDFA synchronization
│   │   └── analytics_service.py    # Aggregated metrics for Chart.js
│   ├── routes/
│   │   ├── web.py                  # HTML view routes (/, /auth, /dfa-lab, /health)
│   │   ├── auth_api.py             # /api/auth/*
│   │   ├── expenses_api.py         # /api/categories, /api/expenses/*
│   │   ├── budgets_api.py          # /api/budgets/*
│   │   ├── analytics_api.py        # /api/analytics/*
│   │   └── dfa_api.py              # /api/dfa/*
│   ├── static/
│   │   ├── css/styles.css          # Responsive design system
│   │   └── js/                     # api.js, auth.js, charts.js, dashboard.js, dfa_visualizer.js
│   └── templates/                  # base.html, auth.html, dashboard.html, dfa_lab.html
└── tests/                          # Unit, integration, auth, DFA, and E2E functional tests
```

---

## Installation & Setup

### Prerequisites
- Python 3.10+ (tested on Python 3.14.3)
- `pip` (`python -m pip`)

### 1. Clone / Open Project Directory
```bash
cd c:\Users\Lenovo\Music\expense
```

### 2. (Optional) Create & Activate Virtual Environment
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies
```bash
python -m pip install -r requirements.txt
```

### 4. Configure Environment (Optional)
Copy `.env.example` to `.env` if you want custom settings:
```powershell
Copy-Item .env.example .env
```
Default values work out of the box (`HOST=127.0.0.1`, `PORT=5000`, `DATABASE_PATH=instance/expense_tracker.db`).

---

## Running the Application

```bash
python run.py
```

On startup, `create_app()` automatically:
1. Initializes the SQLite database schema (`instance/expense_tracker.db`).
2. Inserts the 10 canonical expense categories.
3. Seeds the demo student account (`alex@college.edu` / `student123`) with 4 months of sample budgets and transactions if not already present.

Open **`http://127.0.0.1:5000`** in your browser:
- Click **"Continue as Demo Student (alex@college.edu)"** or register a new account.
- Open **`http://127.0.0.1:5000/dfa-lab`** to interact with the formal 5-tuples, state diagrams, transition tables, and live step simulator.

---

## Running Automated Tests

```bash
python -m unittest discover -s tests -v
```

Latest verified test suite run: **35 passed, 0 failed** (`Ran 35 tests in 25.561s — OK`).

---

## REST API Overview

| Group | Endpoints |
| :--- | :--- |
| **Web Views** | `GET /`, `GET /auth`, `GET /dfa-lab`, `GET /health` |
| **Auth** | `GET /api/auth/me`, `POST /api/auth/register`, `POST /api/auth/login`, `POST /api/auth/demo-login`, `POST /api/auth/logout`, `PATCH /api/auth/currency` |
| **Expenses** | `GET /api/categories`, `GET /api/expenses`, `POST /api/expenses`, `PUT /api/expenses/<id>`, `DELETE /api/expenses/<id>`, `GET /api/expenses/export` |
| **Budgets** | `GET /api/budgets`, `POST /api/budgets`, `GET /api/budgets/transitions` |
| **Analytics** | `GET /api/analytics/overview` |
| **DFA Engine** | `GET /api/dfa/specs`, `POST /api/dfa/validate`, `POST /api/dfa/classify`, `POST /api/dfa/simulate-budget` |

---

## Deploying to Render

This repository includes [render.yaml](render.yaml) and `gunicorn` in [requirements.txt](requirements.txt) for Render deployment.

### Option A: Blueprint Deploy (`render.yaml`)
1. Push the project files to a GitHub repository.
2. On Render, click **New + -> Blueprint** and connect your GitHub repository.
3. Render automatically configures:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn --workers 1 --threads 4 --bind 0.0.0.0:$PORT run:app`
   - **Health Check Path**: `/health`
   - **Environment Variables**: `FLASK_ENV=production`, `SECRET_KEY` (auto-generated), `DATABASE_PATH=instance/expense_tracker.db`

### Option B: Manual Web Service
- **Runtime**: Python
- **Build Command**: `pip install -r requirements.txt`
- **Start Command**: `gunicorn --workers 1 --threads 4 --bind 0.0.0.0:$PORT run:app`
- **Environment Variables**:
  - `FLASK_ENV=production`
  - `SECRET_KEY=<generate-a-long-random-string>`
  - `DATABASE_PATH=instance/expense_tracker.db` *(or `/var/data/expense_tracker.db` if using a Render Persistent Disk)*

> **Database Persistence Note**: Render's Free Web Service tier uses an ephemeral filesystem (so SQLite resets on redeploy/spin-down, and `seed_demo_data` re-populates the demo profile automatically). For persistent user data across redeploys, attach a Render Persistent Disk mounted at `/var/data` (paid Render plan) with `DATABASE_PATH=/var/data/expense_tracker.db`, or migrate to Render PostgreSQL.

---

## Project Documentation

Complete college submission documentation (Abstract, Architecture Diagram, Formal DFA Definitions, Transition Tables, State Diagrams, ER Diagram, Test Results, and 25 Viva Q&As) is located in the [`Documentation/`](Documentation/00_Project_Report_Index.md) directory.
