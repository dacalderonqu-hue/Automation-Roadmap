# Real Estate Lead Intake Automation

## Overview

An event-driven lead management automation built with n8n, Google Sheets, Gmail, and Docker.

The system receives real estate leads through a webhook, validates incoming data, checks for existing customers, and automatically creates or updates CRM records.

It also includes duplicate-event protection, email notifications, execution logging, retry policies, and centralized error handling.

## Business Problem

Real estate agencies receive leads through website forms and need to process them reliably.

Manual processing can cause:
- Duplicate customer records.
- Lost or incorrectly entered leads.
- Delayed responses.
- Poor visibility into automation failures.

This project automates the lead intake process and improves operational reliability.

## Architecture

1. Webhook receives a lead event.
2. Normalize Lead Data transforms the incoming payload.
3. Find Processed Event checks whether the event was already handled.
4. Check Duplicate Event blocks repeated events.
5. Validate Lead checks required fields and basic data validity.
6. Find Existing Lead searches the CRM by email.
7. Existing leads are updated; new leads are inserted.
8. Invalid leads trigger an email notification for manual review.
9. Processed events and execution outcomes are recorded in Google Sheets.
10. A separate Error Handler workflow sends technical failure notifications and logs errors.

## Features

- Webhook-based event intake.
- Data normalization and validation.
- Google Sheets CRM integration.
- Existing customer lookup and updates.
- Automatic creation of new customer records.
- Duplicate-event protection using event IDs.
- Invalid lead notifications through Gmail.
- Centralized technical error handling.
- Execution and audit logging.
- Retry policies for critical Google Sheets operations.
- Header authentication for webhook requests.

## Technology Stack

- n8n
- Docker Desktop
- Docker Compose
- Google Sheets API
- Gmail API
- PowerShell
- JSON

## Project Structure

```text
04-n8n-lead-automation/
├── docker-compose.yml
├── README.md
├── samples/
│   ├── lead-valid.json
│   ├── lead-invalid.json
│   └── lead-valid1.json
├── workflows/
│   ├── real-estate-lead-automation.json
│   └── real-estate-error-handler.json
└── docs/
```

## Testing

The following scenarios were tested:

- Valid lead creation.
- Existing lead update.
- Invalid lead rejection.
- Gmail notification delivery.
- Technical failure notification.
- Execution logging.
- Duplicate event rejection.
- New event for an existing customer.
- Valid webhook authentication.
- Invalid webhook authentication.
- Published production webhook execution.

## Security Considerations

- Webhook requests require Header Authentication.
- Credentials are stored in n8n credentials.
- Secrets must not be committed to Git.
- Environment-specific configuration should be managed outside the repository.

## Reliability Considerations

- Critical Google Sheets operations use retry policies.
- Technical failures are handled by a separate Error Handler workflow.
- Event IDs prevent repeated processing of previously registered events.

The current implementation uses Google Sheets as a prototype event registry. It does not provide atomic duplicate prevention under concurrent requests.

For production deployments, a database with unique constraints and transactional event registration is recommended.

## Limitations

- Google Sheets is used as a prototype CRM and event registry.
- The current setup runs locally using Docker.
- Production-grade concurrency protection and deployment monitoring are not yet implemented.

## Future Improvements

- PostgreSQL integration.
- Atomic event registration.
- Persistent idempotency and payload integrity checks.
- Automated integration testing.
- Production deployment.
- Monitoring and alerting improvements.