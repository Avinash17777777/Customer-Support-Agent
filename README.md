# Customer Support Agent

An AI-powered customer support application designed to help users get answers to support questions, find product information, and handle order-related queries through a web interface.

**Author:** Avinash Kumar Singh  
**GitHub:** [Avinash17777777](https://github.com/Avinash17777777)  
**Repository:** [Customer-Support-Agent](https://github.com/Avinash17777777/Customer-Support-Agent)

---

## Overview

Customer Support Agent combines a web frontend with a Python backend. The backend uses FastAPI and includes an AI agent, retrieval-augmented generation (RAG) components, authentication, and tools for product and order-related operations.

The repository also contains evaluation scripts and automated tests for important backend components.

## Features

- **AI support agent:** Handles customer-support conversations.
- **Knowledge-base Q&A:** RAG components retrieve information from support documents.
- **Product tools:** Includes tools for product-related queries.
- **Order tools:** Includes tools for order-related operations.
- **Authentication:** Backend authentication and dependency modules.
- **Web interface:** Frontend application built with React and Vite.
- **Evaluation and tests:** Includes evaluation scripts and tests for database, tools, and RAG functionality.

## Technology Stack

| Area | Technologies |
|---|---|
| Backend | Python, FastAPI |
| Frontend | React, Vite, JavaScript |
| Database | SQLite |
| AI workflow | LangGraph-based agent components |
| Retrieval | RAG |
| Testing | pytest |

## Project Structure

```text
Customer-Support-Agent/
├── backend/
│   └── app/
│       ├── agent_v2.py
│       ├── auth.py
│       ├── config.py
│       ├── database.py
│       ├── dependencies.py
│       ├── llm_client.py
│       ├── main.py
│       ├── rag/
│       └── tools/
├── frontend/
│   ├── src/
│   ├── package.json
│   └── vite.config.js
├── data/
│   └── documents/
├── database/
│   ├── schema.sql
│   └── seed.sql
├── evaluation/
├── tests/
├── requirements.txt
├── run_script.py
└── .env.example
```

*The tree above highlights the main application areas; some generated, local, and dependency files are intentionally omitted.*

## Getting Started

### Prerequisites

Install the following before running the project:

- Python (use a version compatible with the packages in `requirements.txt`)
- Node.js and npm
- Git

### 1. Clone the repository

```bash
git clone https://github.com/Avinash17777777/Customer-Support-Agent.git
cd Customer-Support-Agent
```

### 2. Set up the backend

Create and activate a virtual environment.

**Windows PowerShell:**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the Python dependencies:

```powershell
pip install -r requirements.txt
```

Create your local environment file from the example:

```powershell
Copy-Item .env.example .env
```

Open `.env` and fill in the required values for the services you configure. Keep real credentials private; never commit `.env`.

Start the FastAPI application from the project root:

```powershell
uvicorn backend.app.main:app --reload
```

The API documentation is normally available at:

- `http://127.0.0.1:8000/docs`
- `http://127.0.0.1:8000/redoc`

### 3. Set up the frontend

Open a second terminal:

```powershell
cd frontend
npm install
npm run dev
```

Vite will print the local frontend URL in the terminal. Open that URL in your browser.

> If your local frontend or backend uses a different port or start command, follow the values configured in the project files.

## Tests and Evaluation

The repository includes pytest tests under `tests/` and evaluation scripts under `evaluation/`.

To run the automated tests from the project root:

```bash
pytest
```

Evaluation scripts can be run individually with Python. Check each script for its required inputs and configuration before running it.

## Environment Variables and Security

- Keep API keys, passwords, tokens, and other secrets in your local `.env` file.
- Do not commit `.env` or paste credentials into issues, screenshots, or documentation.
- Use `.env.example` to document variable names without real secret values.
- Do not publish local database files containing personal or customer information.
- Review authentication, CORS, and deployment settings before exposing the application publicly.

## Before Pushing to GitHub

Do not commit local environments, dependency folders, caches, secrets, or local database files. Review `.gitignore` and `git status` before pushing.

Typical local-only items include:

```gitignore
.env
.venv/
venv/
node_modules/
__pycache__/
*.pyc
.pytest_cache/
data/*.db
data/**/*.sqlite
```

Only exclude database files if they are local runtime data. If the project requires a clean, non-sensitive database or seed data, document and distribute that separately.

## Author

**Avinash Kumar Singh**

- GitHub: [@Avinash17777777](https://github.com/Avinash17777777)

---

If you find an issue or have a suggestion, please open an issue in the GitHub repository.
