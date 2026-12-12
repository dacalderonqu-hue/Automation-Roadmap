# Project 07: Advanced n8n + PostgreSQL Business Automation

## Overview

This project implements an automated customer registration system using n8n, PostgreSQL, Docker, and Gmail.

The system receives customer registration events through an authenticated HTTP webhook, validates incoming data, prevents duplicate event processing, stores customer records in PostgreSQL, and sends email notifications.

It also tracks notification delivery status and records errors when email delivery fails.

The project demonstrates how to build reliable, database-backed business automation with idempotent processing, transactional database operations, and structured error handling.

## Business Problem

Business applications frequently receive repeated webhook events because of network interruptions, client retries, or repeated requests.

Without proper event handling, these requests can create duplicate records and send unnecessary notifications.

This project addresses that problem through database-level idempotency, atomic customer registration, and independent notification auditing.

## Architecture

```text
External Application
        |
        v
Authenticated n8n Webhook
        |
        v
Input Validation
        |
        v
Atomic Event Processing
        |
        v
PostgreSQL
   |         |
   |         +--> Duplicate Event Response
   |
   v
Customer Registration
        |
        v
Gmail Notification
   |         |
   |         +--> Notification Failure
   |                    |
   v                    v
Notification Success / Failure Logging
        |
        v
HTTP Response
```

## Technologies

- n8n
- PostgreSQL 17
- Docker and Docker Compose
- SQL
- Gmail integration
- REST APIs and HTTP webhooks
- PowerShell for integration testing

## Functional Requirements

1. Receive customer registration events through an HTTP POST webhook.
2. Authenticate incoming requests using Header Authentication.
3. Validate required customer information.
4. Prevent duplicate event processing.
5. Insert new customers and update existing customer records.
6. Send email notifications after successful registration.
7. Handle notification failures without rolling back customer registration.
8. Maintain notification audit records in PostgreSQL.
9. Return structured HTTP responses for successful, duplicate, invalid, and notification-failure scenarios.

## Database Design

The project uses two PostgreSQL tables.

### customers

Stores customer registration information.

| Column | Description |
|---|---|
| id | Primary key |
| external_customer_id | Unique external customer identifier |
| full_name | Customer name |
| email | Customer email |
| phone | Optional phone number |
| created_at | Record creation timestamp |
| updated_at | Last modification timestamp |

### processed_events

Tracks incoming events and notification delivery status.

| Column | Description |
|---|---|
| id | Primary key |
| event_id | Unique event identifier |
| event_type | Event classification |
| external_customer_id | Associated customer identifier |
| processed_at | Event processing timestamp |
| notification_status | Notification state: pending, sent, or failed |
| notification_error | Error description when notification fails |
| notification_attempted_at | Last notification attempt timestamp |

## Database Reliability

The project implements:

- Unique constraints for event and customer identifiers.
- Duplicate event prevention using `ON CONFLICT DO NOTHING`.
- Customer insert/update operations using PostgreSQL UPSERT.
- Atomic event registration and customer processing through Common Table Expressions (CTEs).
- Notification audit updates using PostgreSQL UPDATE statements.

The atomic processing operation ensures that event registration and customer modification succeed or fail together.

Notification delivery is handled separately from customer registration. Therefore, an email failure does not undo a successful database transaction.

## Webhook Contract

**Method:** POST

**Endpoint:** `/webhook/customer-registration`

**Authentication:** Header Authentication

Header:

```text
X-Automation-Key: YOUR_CONFIGURED_SECRET
```

Example request:

```json
{
  "event_id": "evt-1008",
  "event_type": "customer.created",
  "external_customer_id": "cust-1008",
  "full_name": "Final Test Customer",
  "email": "final.test@example.com",
  "phone": "+50688889999"
}
```

### Successful Response

```json
{
  "success": true,
  "status": "processed",
  "customer_id": 42,
  "external_customer_id": "cust-1008",
  "message": "Customer registered successfully"
}
```

### Duplicate Event Response

```json
{
  "success": true,
  "status": "duplicate",
  "message": "This event has already been processed"
}
```

### Validation Failure Response

HTTP 400:

```json
{
  "success": false,
  "error": "validation_failed",
  "message": "Required customer fields are missing or empty"
}
```

### Notification Failure Response

HTTP 200:

```json
{
  "success": true,
  "status": "notification_failed",
  "customer_registered": true,
  "notification_sent": false,
  "message": "Customer registered successfully, but email notification failed"
}
```

## Error Handling and Notification Auditing

The workflow separates customer registration from email notification delivery.

- Successful email notifications are recorded with status `sent`.
- Failed email notifications are recorded with status `failed`.
- Notification errors are stored in `notification_error`.
- Notification timestamps are recorded in PostgreSQL.
- Customer registration remains committed even if Gmail fails.

This approach prevents notification failures from undoing successful customer registrations.

## Project Structure

```text
07-n8n-postgresql-automation/
│   README.md
│
├── docs/
│   ├── ARCHITECTURE.md
│   ├── RUNBOOK.md
│   └── TESTING.md
│
├── sql/
│   ├── schema.sql
│   └── process_customer_event.sql
│
└── test-data/
    ├── customer-valid.json
    ├── customer-invalid.json
    ├── customer-email-failure.json
    └── additional test payloads
```

## Documentation

Detailed technical documentation is available in the `docs/` directory.

| Document | Description |
|---|---|
| [Architecture](docs/ARCHITECTURE.md) | Workflow design, components, database design, and processing logic |
| [Runbook](docs/RUNBOOK.md) | Operational commands, service management, webhook testing, and troubleshooting |
| [Testing](docs/TESTING.md) | Test scenarios, expected results, and verification procedures |

## Testing

The workflow was tested using PowerShell HTTP requests and direct PostgreSQL queries.

Verified scenarios:

- Successful customer registration.
- Duplicate event submission.
- Invalid payload rejection.
- Existing customer update.
- Successful Gmail notification.
- Gmail notification failure.
- Notification success audit logging.
- Notification failure audit logging.
- Preservation of customer registration after notification failure.
- Correct HTTP responses for successful, duplicate, invalid, and notification-failure scenarios.

The documented tests were manually executed integration scenarios.

See [Testing Documentation](docs/TESTING.md) for details.

## Setup and Configuration

1. Start the PostgreSQL and n8n Docker containers.
2. Execute `sql/schema.sql` against the project database.
3. Configure PostgreSQL credentials in n8n.
4. Configure Gmail credentials in n8n.
5. Configure Header Authentication for the webhook.
6. Import or recreate the n8n workflow.
7. Configure the webhook and database connections.
8. Execute test requests using the JSON payloads in `test-data/`.

See the [Operations Runbook](docs/RUNBOOK.md) for detailed operational instructions.

Do not commit `.env` files, passwords, authentication secrets, or exported credentials to version control.

## Known Limitations and Future Improvements

- Current validation checks that required fields are not empty; it does not implement comprehensive email or phone validation.
- Notification failures are logged but are not automatically retried.
- The notification recipient is configured statically in the Gmail node.
- A separate scheduled retry workflow could process failed notifications without re-registering customers.
- Additional monitoring and operational alerting could improve production readiness.
- Concurrent request and load testing have not yet been implemented.

## Implementation Status

- [x] Project structure created
- [x] Requirements documented
- [x] Database schema implemented
- [x] Database idempotency and atomic processing tested
- [x] PostgreSQL integration configured
- [x] n8n workflow implemented
- [x] Authentication configured
- [x] Input validation implemented
- [x] Duplicate event prevention implemented
- [x] Gmail notifications configured
- [x] Notification success and failure logging implemented
- [x] Error handling implemented
- [x] Manual end-to-end integration testing completed
- [x] Operational documentation created
- [x] Architecture documentation created
- [x] Testing documentation created

## Learning Objectives

- Design database-backed automation workflows.
- Integrate n8n with PostgreSQL.
- Implement reliable idempotent event processing.
- Apply webhook authentication and input validation.
- Handle workflow failures independently from database transactions.
- Implement notification auditing.
- Build maintainable business automation systems.