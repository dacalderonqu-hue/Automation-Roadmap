# Testing Documentation

## 1. Purpose

This document describes the functional and integration tests performed on the Customer Registration Automation system.

Testing covers webhook validation, event idempotency, PostgreSQL persistence, and Gmail notification handling.

## 2. Test Environment

| Component | Configuration |
|---|---|
| Operating System | Windows |
| Workflow Engine | n8n |
| Database | PostgreSQL 17 |
| Deployment | Docker |
| Notification Service | Gmail |
| API Testing | PowerShell Invoke-RestMethod |

## 3. Test Scenarios

### Test 1: Valid Customer Registration

**Objective:** Verify that a valid customer registration event is processed successfully.

**Input:** Valid JSON payload containing all required customer fields.

**Expected result:**
- HTTP 200 response.
- Status `processed`.
- Customer inserted into PostgreSQL.
- Event recorded in `processed_events`.
- Gmail notification sent.

**Actual result:** PASS.

### Test 2: Duplicate Event Prevention

**Objective:** Verify that submitting the same event ID twice does not create duplicate records.

**Input:** Re-submit an event that has already been processed.

**Expected result:**
- HTTP 200 response.
- Status `duplicate`.
- No additional customer registration.
- No additional Gmail notification.

**Actual result:** PASS.

### Test 3: Invalid Payload Rejection

**Objective:** Verify that requests missing required fields are rejected.

**Input:** JSON payload with an empty required email field.

**Expected result:**
- HTTP 400 response.
- Status `validation_failed`.
- No customer registration.

**Actual result:** PASS.

### Test 4: Successful Email Notification

**Objective:** Verify that Gmail notification delivery is recorded correctly.

**Input:** Valid registration event with a working Gmail configuration.

**Expected result:**
- Customer registration succeeds.
- Gmail notification is sent.
- `notification_status` is updated to `sent`.
- `notification_error` is cleared.

**Actual result:** PASS.

### Test 5: Failed Email Notification

**Objective:** Verify that email failures are handled without rolling back customer registration.

**Input:** Valid registration event while the Gmail node uses an invalid recipient address for testing.

**Expected result:**
- Customer registration succeeds.
- Gmail failure is captured.
- `notification_status` is updated to `failed`.
- The error message is stored in PostgreSQL.
- The workflow returns a notification failure response.

**Actual result:** PASS.

Verified error message:

`Invalid email address (item 0)`

The Gmail recipient configuration was restored after testing.

### Test 6: PostgreSQL Persistence

**Objective:** Verify that customer and event records persist correctly.

**Verification:**
- Customer records were inspected in the `customers` table.
- Event records were inspected in `processed_events`.
- Duplicate event IDs were confirmed to have only one event record.
- Notification success and failure statuses were verified.

**Actual result:** PASS.

## 4. Test Results Summary

| Test | Description | Result |
|---|---|---|
| 1 | Valid customer registration | PASS |
| 2 | Duplicate event prevention | PASS |
| 3 | Invalid payload rejection | PASS |
| 4 | Successful email notification | PASS |
| 5 | Failed email notification | PASS |
| 6 | PostgreSQL persistence | PASS |

**Overall result: 6/6 functional and integration scenarios passed.**

## 5. Known Testing Limitations

The following tests have not yet been implemented:

- Automated end-to-end test execution.
- Concurrent webhook requests using the same event ID.
- Load and performance testing.
- Automatic notification retry testing.
- Security penetration testing.

## 6. Conclusion

The Customer Registration Automation system successfully passed the documented functional and integration scenarios.

The tests demonstrate that the workflow can validate incoming requests, process customer registrations, prevent duplicate events, persist data in PostgreSQL, and handle Gmail notification failures independently from customer registration.