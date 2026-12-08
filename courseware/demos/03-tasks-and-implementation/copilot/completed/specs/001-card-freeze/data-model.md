# Data Model: Freeze and unfreeze a card

## Card (table `cards`)

| Field | Change |
|---|---|
| `status` | `active` → `frozen` → `active`; `active` or `frozen` → `closed` |
| `frozen_reason` | new, nullable: `suspected_fraud`, `misplaced`, or `customer_request` while frozen; cleared on unfreeze and close |

## State transitions

| From | Freeze | Unfreeze | Close |
|---|---|---|---|
| active | frozen | 409 `card_not_frozen` | closed |
| frozen | 409 `card_already_frozen` | active | closed |
| closed | 409 `card_closed` | 409 `card_not_frozen` | 409 `card_already_closed` |
