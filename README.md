# Equipment Maintenance Tracker

A REST API for tracking equipment, maintenance requests, and technician actions.

## Tech stack
- Python
- FastAPI
- PostgreSQL
- Psycopg

## API endpoints

| Resource | Endpoints |
| --- | --- |
| Equipment | GET, POST, PUT, DELETE |
| Requests | GET, POST, PUT, DELETE |
| Actions | GET, POST, PUT, DELETE |

## Run locally

Activate the virtual environment in Windows CMD:

    .venv\Scripts\activate.bat

Start the API:

    python -m uvicorn app.main:app --reload

Open the interactive API documentation at:
http://127.0.0.1:8000/docs

## PostgreSQL setup

1. Install PostgreSQL and create a database.
2. Run the SQL scripts in this order against that database:
   - `01_equipment.sql`
   - `02_request.sql`
   - `03_action.sql`
3. Copy `.env.example` to `.env` and enter your database credentials.

In Windows CMD:

```cmd
copy .env.example .env
```

The API reads these settings from `.env` when connecting to PostgreSQL.

## Install dependencies

Create and activate a virtual environment in Windows CMD:

```cmd
python -m venv .venv
.venv\Scripts\activate.bat
```

Install the required packages:

```cmd
pip install -r requirements.txt
```