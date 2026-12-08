# Contract: `POST /payments`, daily-limit rejection

The request and the existing responses are unchanged. One new rejection code:

```http
HTTP/1.1 422 Unprocessable Content
Content-Type: application/problem+json
```

```json
{
  "type": "https://problems.payments.example/daily-outbound-limit-exceeded",
  "title": "Daily outbound limit exceeded",
  "status": 422,
  "detail": "The standard tier allows 5,000.00 USD of outbound payments per UTC day; 500.00 USD remains today.",
  "code": "daily_outbound_limit_exceeded",
  "payment_id": "PAY-…"
}
```

A replay of the same request returns the same body with `Idempotent-Replayed: true`.
