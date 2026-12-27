# Equipment Maintenance Tracker

A REST API for managing equipment, maintenance requests, and technician actions.

## Tech Stack

- Python
- FastAPI
- PostgreSQL
- Psycopg
- Pydantic

## Features

- Manage equipment records.
- Create and track maintenance requests.
- Assign and record technician actions.
- Retrieve, update, and delete records.
- Handle invalid requests and missing records with appropriate HTTP status codes.
- Connect to PostgreSQL using environment variables.

## API Endpoints

| Resource | Endpoints |
|---|---|
| Equipment | GET, POST, PUT, DELETE |
| Requests | GET, POST, PUT, DELETE |
| Actions | GET, POST, PUT, DELETE |

## Installation

Clone the repository:

```bash
git clone https://github.com/sadiqqmohdd/Equipment-Maintenance-Tracker.git
cd Equipment-Maintenance-Tracker
```

Create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## PostgreSQL Setup

1. Install PostgreSQL.
2. Create a database.
3. Execute the SQL scripts in this order:

   - `01_equipment.sql`
   - `02_request.sql`
   - `03_action.sql`

4. Create your environment file:

```bash
copy .env.example .env
```

5. Update `.env` with your PostgreSQL credentials:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=your_database_name
DB_USER=your_username
DB_PASSWORD=your_password
```

Keep your actual `.env` file private. Never upload database passwords to GitHub.

## Run the Application

Start the FastAPI server:

```bash
python -m uvicorn app.main:app --reload
```

Open the interactive API documentation:

http://127.0.0.1:8000/docs

## Project Structure

```text
Equipment-Maintenance-Tracker/
│
├── app/
│   ├── __init__.py
│   ├── database.py
│   └── main.py
│
├── 01_equipment.sql
├── 02_request.sql
├── 03_action.sql
├── .env.example
├── .gitignore
├── requirements.txt
├── test_db.py
└── README.md
```