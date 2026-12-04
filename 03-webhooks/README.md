# Webhook Receiver - Lead Management Automation

## Overview

A Python Flask application that receives webhook events for a real estate lead management system.

The application validates incoming JSON payloads, checks required fields, prevents duplicate event processing, and returns appropriate HTTP status codes.

## Technologies

- Python 3.14
- Flask
- Pytest
- HTTP / REST
- JSON

## Project Structure

```text
03-webhooks/
├── webhook_receiver.py
├── test_webhook.py
├── README.md
└── requirements.txt
```

## Installation

Clone the repository and navigate to the project directory.

Create a virtual environment:

```powershell
py -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
py -m pip install -r requirements.txt
```

## Run the Application

```powershell
py .\webhook_receiver.py
```

The application runs locally at:

`http://127.0.0.1:5000`

## Webhook Endpoint

**Method:** POST

**Endpoint:** `/webhook/leads`

**Content-Type:** `application/json`

### Example Payload

```json
{
  "event_id": "evt_1001",
  "event": "lead.created",
  "data": {
    "name": "Michael Scott",
    "email": "michael@example.com"
  }
}
```

## Features

- JSON payload validation
- Required field validation
- Event type validation
- Duplicate event detection
- HTTP status code handling
- Automated testing with Pytest

## Automated Tests

Run the test suite:

```powershell
py -m pytest -v
```

Tests cover:

1. Valid lead submission
2. Duplicate event detection
3. Invalid JSON payload
4. Missing event ID
5. Missing lead fields
6. Unsupported event type

## Current Limitations

This project uses an in-memory Python set to track processed events.

This is suitable for a learning prototype but not production. A production implementation should use persistent storage, atomic uniqueness constraints, webhook signature verification, and appropriate logging.

## Learning Objectives

- Understand event-driven automation
- Build HTTP endpoints with Flask
- Process JSON webhook payloads
- Implement basic idempotency
- Write automated API tests
- Handle invalid requests
