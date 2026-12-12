# Operations Runbook

## 1. Purpose

This runbook documents the routine operational procedures for the Customer Registration Automation project.

It provides instructions for starting services, accessing PostgreSQL, testing the webhook, reviewing logs, and troubleshooting common issues.

## 2. System Components

| Component | Purpose | Access |
|---|---|---|
| n8n | Workflow orchestration | http://localhost:5678 |
| PostgreSQL | Persistent data storage | localhost:5433 |
| Docker | Container management | PowerShell |
| Gmail | Registration notifications | Configured n8n credential |

## 3. Start Services

Open PowerShell and navigate to the directory containing the Docker Compose file.

Start the services:

```powershell
docker compose up -d
```

Verify running containers:

```powershell
docker ps
```

Expected containers:

- automation-postgres
- n8n

Open the n8n interface:

http://localhost:5678

## 4. Stop Services

From the directory containing the Docker Compose file:

```powershell
docker compose stop
```

This stops the services without deleting their persistent data.

**Important:** Never run `docker compose down -v` for routine maintenance. The `-v` option deletes associated volumes and can destroy database data.

## 5. PostgreSQL Access

Connect to the PostgreSQL database:

```powershell
docker exec -it automation-postgres psql -U automation_user -d automation_db
```

Useful PostgreSQL commands:

List tables:

```sql
\dt
```

Inspect customers:

```sql
SELECT * FROM customers ORDER BY created_at DESC LIMIT 20;
```

Inspect processed events:

```sql
SELECT * FROM processed_events ORDER BY processed_at DESC LIMIT 20;
```

Inspect notification failures:

```sql
SELECT
    event_id,
    notification_status,
    notification_error,
    notification_attempted_at
FROM processed_events
WHERE notification_status = 'failed';
```

Exit PostgreSQL:

```sql
\q
```

## 6. n8n PostgreSQL Connection

The n8n PostgreSQL credential uses the following configuration:

| Setting | Value |
|---|---|
| Host | host.docker.internal |
| Port | 5433 |
| Database | automation_db |
| User | automation_user |
| SSL | Disabled |

The password is stored in the n8n credential configuration and must not be committed to Git.

## 7. Webhook Testing

### Test endpoint

```text
http://localhost:5678/webhook-test/customer-registration
```

The workflow must be listening for a test event before this endpoint can receive requests.

### Production endpoint

```text
http://localhost:5678/webhook/customer-registration
```

The workflow must be active to use the production endpoint.

### Example PowerShell request

The following example assumes the test payload is saved as `customer-valid.json` in the project's `test-data` directory.

```powershell
$headers = @{
    "X-Automation-Key" = "YOUR_LOCAL_WEBHOOK_SECRET"
}

$payload = Get-Content `
    ".\07-n8n-postgresql-automation\test-data\customer-valid.json" `
    -Raw

Invoke-RestMethod `
    -Uri "http://localhost:5678/webhook-test/customer-registration" `
    -Method POST `
    -Headers $headers `
    -ContentType "application/json" `
    -Body $payload
```

Replace the placeholder with the locally configured webhook secret. Never commit the actual secret.

## 8. Container Logs

Inspect PostgreSQL logs:

```powershell
docker logs --tail 100 automation-postgres
```

Inspect n8n logs:

```powershell
docker logs --tail 100 n8n
```

Follow logs continuously:

```powershell
docker logs -f n8n
```

Press `Ctrl + C` to stop following logs.

## 9. Troubleshooting

### Webhook does not respond

- Verify that n8n is running.
- Confirm that the workflow is listening for test events.
- Check that the request uses the correct endpoint.
- Verify the Header Auth credential.

### PostgreSQL connection fails

- Verify that the PostgreSQL container is running.
- Confirm the n8n credential uses `host.docker.internal` and port `5433`.
- Inspect PostgreSQL container logs.

### Duplicate event response

The workflow uses the unique `event_id` to prevent duplicate processing.

A previously processed event returns a duplicate response and does not trigger another customer registration or email notification.

Use a new event ID when testing a new registration.

### Email notification fails

- Check the Gmail credential.
- Verify the configured notification recipient.
- Inspect the Gmail node's error output.
- Check `notification_status` and `notification_error` in PostgreSQL.

A notification failure does not undo a successful customer registration.

## 10. Security and Maintenance

- Never commit `.env` files or real credentials.
- Never publish webhook authentication secrets.
- Do not export credentials with workflow files.
- Keep database backups before performing maintenance.
- Avoid destructive Docker volume operations.
- Review container logs when investigating failures.

## 11. Known Limitations

- Webhook validation currently checks required fields for non-empty values only.
- Notification failures are recorded in PostgreSQL, but automatic retry processing is not implemented.
- The notification recipient is configured in the Gmail node rather than dynamically selected per customer.
