# System Architecture

## 1. Overview

The Customer Registration Automation system is an event-driven workflow built with n8n, PostgreSQL, Docker, and Gmail.

It receives customer registration events through an authenticated HTTP webhook, validates the incoming data, prevents duplicate event processing, stores customer information, and sends an email notification.

The system separates customer registration from notification delivery so that an email failure does not undo a successful database transaction.

## 2. Architecture Diagram

```mermaid
flowchart TD
    A[External Client] --> B[Authenticated Webhook]
    B --> C{Validate Required Fields}
    C -->|Invalid| D[HTTP 400 Response]
    C -->|Valid| E[PostgreSQL Atomic Transaction]
    E --> F{Event Processed?}
    F -->|Duplicate| G[Duplicate Response]
    F -->|New Event| H[Preserve Customer Data]
    H --> I[Gmail Notification]
    I -->|Success| J[Log Notification Success]
    I -->|Failure| K[Log Notification Failure]
    J --> L[Success Response]
    K --> M[Notification Failure Response]
```

## 3. Technology Stack

| Technology | Responsibility |
|---|---|
| n8n | Workflow orchestration |
| PostgreSQL | Customer and event persistence |
| Docker | Local service deployment |
| Gmail API | Email notifications |
| PowerShell | Webhook testing and operations |

## 4. Workflow Components

### 4.1 Webhook

The workflow starts with an HTTP POST webhook.

Endpoint:

`/webhook/customer-registration`

Authentication uses Header Auth with the `X-Automation-Key` header.

The incoming request contains:

- Event ID
- Event type
- External customer ID
- Full name
- Email
- Phone (optional)

### 4.2 Input Validation

An IF node checks that all required fields are present and non-empty.

Invalid requests receive an HTTP 400 response.

Valid requests continue to database processing.

### 4.3 Atomic Event Processing

The PostgreSQL node executes a single SQL statement using Common Table Expressions (CTEs).

The transaction:

1. Attempts to insert the event into `processed_events`.
2. Uses the unique `event_id` constraint to prevent duplicate event registration.
3. Inserts or updates the customer only if the event was successfully claimed.
4. Returns either `processed` or `duplicate`.

The `ON CONFLICT DO NOTHING` operation ensures that an already-processed event cannot trigger another customer registration.

The event claim and customer upsert execute as one database statement, preserving transactional consistency.

### 4.4 Duplicate Handling

If the event already exists, the workflow returns a successful HTTP 200 response with status `duplicate`.

The Gmail notification branch is skipped.

### 4.5 Customer Data Preservation

An Edit Fields node preserves the customer registration details required by downstream nodes.

This is necessary because PostgreSQL logging operations return their own query results, which may not contain the original customer information.

### 4.6 Email Notification

The Gmail node sends a notification after successful customer registration.

Its two outputs are handled separately:

**Success output**

- Updates the event notification status to `sent`.
- Clears any previous notification error.
- Records the notification timestamp.
- Returns the customer registration response.

**Error output**

- Updates the notification status to `failed`.
- Stores the Gmail error message.
- Records the notification timestamp.
- Returns a notification failure response.

The workflow uses Continue (using error output) so that Gmail failures can be handled without terminating the entire execution.

## 5. Database Design

### customers

Stores customer registration information.

| Column | Purpose |
|---|---|
| id | Internal primary key |
| external_customer_id | Unique external customer identifier |
| full_name | Customer name |
| email | Customer email |
| phone | Optional phone number |
| created_at | Initial registration timestamp |
| updated_at | Last update timestamp |

### processed_events

Stores event processing and notification audit information.

| Column | Purpose |
|---|---|
| id | Internal primary key |
| event_id | Unique event identifier |
| event_type | Event classification |
| external_customer_id | Associated external customer identifier |
| processed_at | Event processing timestamp |
| notification_status | Notification state |
| notification_error | Notification failure details |
| notification_attempted_at | Last notification attempt timestamp |

## 6. Idempotency and Data Consistency

The system implements event-level idempotency using:

- A unique database constraint on `processed_events.event_id`.
- `INSERT ... ON CONFLICT DO NOTHING`.
- Conditional customer upsert using the successfully claimed event.

This prevents repeated delivery of the same event from creating duplicate customer registrations or triggering duplicate email notifications.

The event claim and customer upsert are performed atomically.

## 7. Error Handling

The workflow handles three main scenarios:

| Scenario | HTTP Response | Result |
|---|---:|---|
| Invalid input | 400 | Request rejected |
| Duplicate event | 200 | Existing event ignored |
| Email failure | 200 | Customer registered, notification failed |
| Successful registration | 200 | Customer registered, notification sent |

The email failure response uses HTTP 200 because the primary customer registration operation succeeded.

## 8. Current Limitations

- Validation checks required fields for non-empty values but does not perform comprehensive data validation.
- Notification retries are not implemented.
- Email recipient configuration is static.
- Notification status records the outcome but does not guarantee delivery or recipient acknowledgement.
- The system does not yet expose a dedicated monitoring dashboard.

## 9. Future Improvements

Potential enhancements include:

- Automatic notification retry processing.
- Exponential backoff for transient failures.
- Stronger email and phone validation.
- Dynamic notification recipients.
- Monitoring and alerting.
- Automated integration tests.
- Deployment to a production environment.