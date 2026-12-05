# Automation Engineering Roadmap

Welcome to my Automation Engineering portfolio.

This repository documents my journey toward becoming an Automation Engineer through practical exercises, projects, and continuous learning.

## Learning Path

### 01 - First API

- HTTP fundamentals
- Python Requests library
- GET and POST requests
- Response handling
- Error handling

[View Project](./01-first-api/)

### 02 - API Simulator

- API integration exercises
- Data processing
- Automation workflows

[View Project](./02-api-simulator/)

### 03 - Webhooks and Event-Driven Automation

**Technologies:** Python, Flask, Pytest, HTTP, JSON

Built a Flask webhook receiver for real estate lead management automation.

Key features:

- HTTP POST endpoint for incoming webhook events
- JSON payload validation
- Duplicate event detection (idempotency)
- HTTP error handling
- Automated tests with Pytest

**Test results:** 6 automated tests passed.

[View Project](./03-webhooks/)

### 04 - Real Estate Lead Intake Automation

**Technologies:** n8n, Docker, Google Sheets, Gmail, JSON, PowerShell

Built an event-driven business automation workflow for real estate lead management.

Key features:

- Webhook-based lead intake
- Automatic data normalization and validation
- Google Sheets CRM integration
- Existing customer updates and new lead creation
- Duplicate event protection
- Automated email notifications
- Centralized error handling
- Execution logging
- Retry policies
- Header authentication

**Testing:** Validated lead processing, duplicate protection, authentication, error notifications, and production webhook execution.

[View Project](./04-n8n-lead-automation/)

## Technologies

- Python
- REST APIs
- Flask
- Pytest
- n8n
- Docker
- Google Sheets
- Git and GitHub
- VS Code

## Objective

Build practical automation solutions, develop strong programming fundamentals, and create a portfolio demonstrating real-world automation engineering skills.