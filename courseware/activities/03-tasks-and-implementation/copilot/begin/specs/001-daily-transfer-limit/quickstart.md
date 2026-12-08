# Quickstart: check the daily limit by hand

Start the service with a fresh database:

```powershell
Remove-Item payments.db -ErrorAction SilentlyContinue
.venv\Scripts\python -m fastapi dev src/payments/main.py
```

In a second terminal, send three payments from the standard account ACC-1001 (limit 5,000.00):

```powershell
$headers = @{ "X-Actor" = "teller-17" }
foreach ($n in 1..3) {
  $body = @{ debtor_account_id = "ACC-1001"; creditor_account_id = "ACC-1002"; amount_minor = 200000; currency = "USD" } | ConvertTo-Json
  $headers["Idempotency-Key"] = "quickstart-$n"
  try { Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/payments -Headers $headers -ContentType "application/json" -Body $body }
  catch { $_.ErrorDetails.Message }
}
```

The first two complete (4,000.00); the third returns the `daily_outbound_limit_exceeded` problem with
"1,000.00 USD remains today".
