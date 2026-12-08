# Data Model: Daily outbound transfer limit

No table or column changes.

## TierPolicy (settings)

| Field | Type | Rule |
|---|---|---|
| `max_payment_minor` | `int` | existing |
| `daily_outbound_limit_minor` | `int`, `> 0` | new; defaults: standard 500000, premium 2500000, business 10000000 |

`PAYMENTS_TIERS` replaces the whole tier table, so an override lists every tier with both fields.

## PaymentContext (in memory)

| Field | Type | Source |
|---|---|---|
| `debtor_outbound_today_minor` | `int` | new: `completed_outbound_total_minor(debtor, since=start_of_utc_day(now), until=start + 1 day)` |

## Payment (table `payments`, unchanged)

What counts toward the total: `debtor_account_id` is the account, `status == "completed"`, and
`created_at` in the current UTC day. A daily-limit rejection is stored with
`status == "rejected"` and `rejection_code == "daily_outbound_limit_exceeded"`.
