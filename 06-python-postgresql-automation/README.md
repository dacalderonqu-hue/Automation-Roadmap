# Project 06: Python API-to-PostgreSQL Automation

## Overview

This project implements an automated data ingestion pipeline using Python, PostgreSQL, and Docker.

The application retrieves records from an external REST API, validates the incoming data, stores valid records in a PostgreSQL database, handles duplicate records, and generates a CSV execution report.

The project demonstrates practical automation engineering concepts, including API integration, database operations, data validation, logging, error handling, idempotency, and automated testing.

## Architecture

```text
External REST API
       |
       v
   API Client
       |
       v
 Data Validation
       |
       v
 PostgreSQL Repository
       |
       v
 PostgreSQL Database
       |
       v
 CSV Report Generator
       |
       v
 Execution Logs
```

## Technologies

- Python 3.14
- PostgreSQL 17
- Docker and Docker Compose
- SQLAlchemy
- Psycopg 3
- Requests
- Pandas
- Python-dotenv
- Pytest

## Project Structure

```text
06-python-postgresql-automation/
│
├── data/
├── logs/
├── reports/
├── sql/
│   └── 01_create_tables.sql
│
├── src/
│   ├── __init__.py
│   ├── api_client.py
│   ├── database.py
│   ├── logger.py
│   ├── main.py
│   ├── report_generator.py
│   ├── repository.py
│   └── validators.py
│
├── tests/
│   ├── __init__.py
│   ├── test_api_client.py
│   ├── test_report_generator.py
│   ├── test_repository.py
│   └── test_validators.py
│
├── .env.example
├── .gitignore
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Features

### 1. API Integration

Retrieves posts from the JSONPlaceholder REST API using Python Requests.

- HTTP GET requests
- Request timeout configuration
- HTTP error handling
- Response processing

### 2. Data Validation

Validates incoming records before database insertion.

Checks include:

- Required fields
- Valid integer identifiers
- Non-empty titles
- Non-empty body content

Invalid records are rejected and logged.

### 3. PostgreSQL Integration

Uses SQLAlchemy and Psycopg to interact with PostgreSQL.

Database operations include:

- Insert records
- Retrieve records
- Update records
- Delete records

SQL queries use parameterized values.

### 4. Duplicate Handling and Idempotency

The database enforces a UNIQUE constraint on `external_id`.

The ingestion process uses:

`ON CONFLICT (external_id) DO NOTHING`

This prevents duplicate records when the same API data is processed repeatedly.

### 5. Logging and Error Handling

The application logs execution events to:

- Terminal
- `logs/automation.log`

Logging levels distinguish between informational messages, warnings, and errors.

### 6. Automated Reporting

Pandas generates a CSV report after each successful ingestion.

Reports include:

- Execution timestamp
- Total records retrieved
- Records inserted
- Duplicate records skipped
- Invalid records rejected

Generated reports are stored in the `reports/` directory.

## Installation and Setup

### Prerequisites

- Python 3.14 or compatible version
- Docker Desktop
- Git

### 1. Clone the repository

```powershell
git clone https://github.com/dacalderonqu-hue/Automation-Roadmap.git
cd Automation-Roadmap/06-python-postgresql-automation
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a local `.env` file using the example:

```powershell
Copy-Item .env.example .env
```

Configure `POSTGRES_PASSWORD` in `.env`.

Do not commit the actual `.env` file to Git.

### 5. Start PostgreSQL

```powershell
docker compose up -d
```

Check the container:

```powershell
docker compose ps
```

PostgreSQL is exposed on host port `5433` and uses port `5432` inside the container.

### 6. Verify database connectivity

```powershell
python -m src.database
```

Expected output:

```text
Connected to database: automation_db
Connected as user: automation_user
```

### 7. Create the database table

Connect to PostgreSQL:

```powershell
docker exec -it automation-postgres psql -U automation_user -d automation_db
```

Execute the schema:

```sql
CREATE TABLE IF NOT EXISTS posts (
    id SERIAL PRIMARY KEY,
    external_id INTEGER NOT NULL UNIQUE,
    user_id INTEGER NOT NULL,
    title TEXT NOT NULL,
    body TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

Exit PostgreSQL:

```sql
\q
```

## Running the Automation

From the project root, execute:

```powershell
python -m src.main
```

The application will:

1. Retrieve posts from the external API.
2. Validate incoming records.
3. Insert valid records into PostgreSQL.
4. Skip duplicates.
5. Log execution results.
6. Generate a CSV report.

## Running Tests

Execute the automated test suite:

```powershell
python -m pytest -v
```

The tests cover:

- API client behavior
- HTTP error handling
- Data validation
- Database repository operations
- CSV report generation

**Latest verified result:** 11 tests passed.

Repository tests use the configured PostgreSQL database.

## Example Execution Results

On subsequent executions, records already stored in the database are skipped.

Example:

```text
Total retrieved: 100
Inserted: 0
Skipped: 100
Invalid: 0
```

The CSV report provides a summary of each execution.

## Engineering Concepts Demonstrated

- REST API integration
- Python modular architecture
- PostgreSQL database management
- SQLAlchemy and parameterized SQL
- Data validation
- Database transactions
- Idempotent ingestion
- Logging and exception handling
- Automated testing
- CSV reporting
- Docker containerization
- Environment variable management

## Current Limitations

- Uses JSONPlaceholder as a demonstration API.
- Runs locally rather than as a continuously scheduled service.
- Processes records sequentially.
- Duplicate protection is enforced at the database level, but the ingestion workflow does not yet implement batch optimization or distributed processing.

## Future Improvements

- Scheduled ingestion using n8n.
- Retry strategies for transient API failures.
- Batch processing for larger datasets.
- Database migrations.
- Dockerized Python application.
- Production monitoring and alerting.

---

**Portfolio:** [Automation Roadmap](https://github.com/dacalderonqu-hue/Automation-Roadmap)