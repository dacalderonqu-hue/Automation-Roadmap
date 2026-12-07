# Python Reporting Engine

## Overview

A Python-based reporting automation system that retrieves data from an external REST API, processes and cleans records using Pandas, and generates CSV reports automatically.

The project demonstrates API integration, data transformation, file generation, logging, exception handling, and automated testing.

## Architecture

The application follows a modular architecture:

1. **APIClient:** Retrieves records from the REST API using the Requests library.
2. **DataProcessor:** Converts API responses into Pandas DataFrames, removes duplicate records, handles missing IDs, and normalizes text fields.
3. **ReportGenerator:** Generates CSV reports from processed data.
4. **Main:** Orchestrates the complete reporting workflow.

## Technologies

- Python
- Requests
- Pandas
- Pytest
- Git

## Project Structure

```text
05-python-reporting-engine/
├── data/
├── logs/
├── reports/
├── src/
│   ├── __init__.py
│   ├── api_client.py
│   ├── data_processor.py
│   ├── main.py
│   └── report_generator.py
├── tests/
│   ├── __init__.py
│   ├── test_api_client.py
│   ├── test_data_processor.py
│   ├── test_integration.py
│   └── test_report_generator.py
├── README.md
└── requirements.txt
```

## Installation

Clone the repository and navigate to the project directory.

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

## Usage

Run the reporting engine:

```powershell
python -m src.main
```

The application retrieves posts from JSONPlaceholder, processes the records, and generates a CSV report.

The generated report is saved in:

```text
reports/processed_posts.csv
```

Execution logs are saved in:

```text
logs/reporting_engine.log
```

## Testing

Run the complete automated test suite:

```powershell
python -m pytest -v
```

The test suite covers:

- Successful API requests and connection failures.
- Duplicate record removal.
- Missing ID handling.
- Text normalization.
- CSV