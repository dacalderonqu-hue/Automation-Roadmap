# Automation Engineering Portfolio

Welcome to my Automation Engineering portfolio.

This repository documents my journey toward becoming an Automation Engineer through hands-on projects focused on API integrations, event-driven systems, workflow automation, data processing, database engineering, and software testing.

My objective is to design and build reliable automation solutions that solve practical business problems using Python, n8n, APIs, databases, and modern development tools.

## Projects

### 01 - First API Integration

**Technologies:** Python, Requests, REST API, JSON

A foundational project focused on communicating with external APIs using Python.

**Key features:**
- HTTP GET requests.
- JSON response handling.
- Extracting and displaying structured information.
- Basic API integration.

[View Project](./01-first-api/)

### 02 - API Simulator

**Technologies:** Python, Requests, REST API, JSON

A project simulating the submission of customer information to an external API.

**Key features:**
- HTTP POST requests.
- JSON payload creation.
- API response handling.
- Simulated resource creation.
- HTTP status code validation.

[View Project](./02-api-simulator/)

### 03 - Webhooks and Event-Driven Automation

**Technologies:** Python, Flask, Pytest, HTTP, JSON

Built a webhook receiver for real estate lead management automation.

**Key features:**
- HTTP POST endpoint for incoming webhook events.
- JSON payload validation.
- Duplicate event detection (idempotency).
- HTTP error handling.
- Automated testing with Pytest.

**Test results:** 6 automated tests passed.

[View Project](./03-webhooks/)

### 04 - Real Estate Lead Intake Automation

**Technologies:** n8n, Docker, Google Sheets, Gmail, JSON, PowerShell

Built an event-driven business automation workflow for real estate lead management.

**Key features:**
- Webhook-based lead intake.
- Automatic data normalization and validation.
- Google Sheets CRM integration.
- Existing customer updates and new lead creation.
- Duplicate event protection.
- Automated email notifications.
- Centralized error handling.
- Execution logging and retry policies.
- Header authentication.

**Testing:** Validated lead processing, duplicate protection, authentication, error notifications, and webhook execution.

[View Project](./04-n8n-lead-automation/)

### 05 - Python Reporting Engine

**Technologies:** Python, Requests, Pandas, Pytest, REST API, CSV

Developed a modular Python application that retrieves data from an external API, processes records, and generates CSV reports.

**Key features:**
- External API integration.
- Data cleaning and transformation using Pandas.
- Duplicate record removal.
- CSV report generation.
- Structured logging.
- Exception handling.
- Modular application architecture.
- Unit and integration testing.

**Test results:** 8 automated tests passed.

[View Project](./05-python-reporting-engine/)

### 06 - Python API-to-PostgreSQL Automation

**Technologies:** Python, PostgreSQL, SQLAlchemy, Psycopg, Docker, Pandas, Pytest, REST API

Developed an automated data ingestion pipeline that retrieves records from an external REST API, validates incoming data, stores records in PostgreSQL, and generates CSV execution reports.

**Key features:**
- External REST API integration.
- Automated data validation.
- PostgreSQL database integration.
- SQLAlchemy and parameterized SQL queries.
- Database transactions.
- Duplicate prevention using unique constraints and `ON CONFLICT DO NOTHING`.
- CRUD database operations.
- Structured logging and exception handling.
- Automated CSV reporting.
- Docker-based PostgreSQL infrastructure.
- Unit and integration testing.

**Test results:** 11 automated tests passed.

[View Project](./06-python-postgresql-automation/)

### 07 - n8n Customer Registration and PostgreSQL Automation

**Technologies:** n8n, PostgreSQL, Docker, Gmail, SQL, Webhooks, PowerShell

Built an event-driven customer registration automation system that receives webhook events, validates customer information, stores records in PostgreSQL, prevents duplicate event processing, and sends email notifications.

**Key features:**
- Authenticated webhook-based customer registration.
- Required-field validation.
- Atomic event processing using PostgreSQL Common Table Expressions (CTEs).
- Customer creation and update operations.
- Idempotency through unique event identifiers.
- Duplicate event detection and handling.
- Automated Gmail notifications.
- Notification success and failure auditing in PostgreSQL.
- Error handling that preserves successful customer registration when email delivery fails.
- Structured SQL queries and database persistence.

**Testing:** Successfully validated customer registration, duplicate events, invalid payloads, successful notifications, failed notifications, and database persistence through six manual integration scenarios.

[View Project](./07-n8n-postgresql-automation/)

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Workflow Automation | n8n |
| API Integration | REST APIs, HTTP, JSON |
| Web Frameworks | Flask |
| Data Processing | Pandas, CSV |
| Databases | PostgreSQL |
| Database Tools | SQLAlchemy, Psycopg |
| Testing | Pytest |
| Infrastructure | Docker, Docker Compose |
| Version Control | Git, GitHub |
| Development Environment | VS Code, PowerShell |

## Engineering Focus

My learning path focuses on developing practical skills in:

- Business process automation.
- API integration and communication.
- Event-driven architectures and webhooks.
- Data processing and reporting.
- Database integration and management.
- Error handling and logging.
- Automated testing and debugging.
- Idempotent data processing.
- Transactional data operations.
- Building maintainable and reusable applications.

## Roadmap

The first seven projects establish a foundation in Python development, API integrations, event-driven automation, n8n workflows, data processing, PostgreSQL database engineering, and reliable business process automation.

The next stage will focus on more advanced automation engineering concepts, including:

- Scheduled and event-driven automation.
- Advanced Python and PostgreSQL integrations.
- Scalable data processing.
- Production-oriented error handling and monitoring.
- Automated notification recovery and retry mechanisms.
- End-to-end business process automation.
- Deployment and automation infrastructure.

---

**Portfolio:** [Automation Roadmap on GitHub](https://github.com/dacalderonqu-hue/Automation-Roadmap)