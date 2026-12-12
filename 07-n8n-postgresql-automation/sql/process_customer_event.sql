
WITH claimed_event AS (
    INSERT INTO processed_events (
        event_id,
        event_type,
        external_customer_id
    )
    VALUES (
        'evt-002',
        'customer.created',
        'cust-002'
    )
    ON CONFLICT (event_id) DO NOTHING
    RETURNING event_id
),
upserted_customer AS (
    INSERT INTO customers (
        external_customer_id,
        full_name,
        email,
        phone
    )
    SELECT
        'cust-002',
        'Sarah Johnson',
        'sarah.johnson@example.com',
        '+50687776655'
    FROM claimed_event
    ON CONFLICT (external_customer_id)
    DO UPDATE SET
        full_name = EXCLUDED.full_name,
        email = EXCLUDED.email,
        phone = EXCLUDED.phone,
        updated_at = CURRENT_TIMESTAMP
    RETURNING id, external_customer_id
)
SELECT
    CASE
        WHEN EXISTS (SELECT 1 FROM claimed_event)
        THEN 'processed'
        ELSE 'duplicate'
    END AS result,
    (SELECT id FROM upserted_customer) AS customer_id,
    'cust-002' AS external_customer_id;
