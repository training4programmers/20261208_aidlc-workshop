# Feature Specification: Daily outbound transfer limit

**Feature Branch**: `001-daily-transfer-limit`

**Created**: 2026-11-17

**Status**: Approved

**Input**: User description: "CR-2048: Daily outbound transfer limit"

## Clarifications

### Session 2026-11-17

- Q: What counts as "a day" for the limit? → A: The UTC calendar day, 00:00:00 to 23:59:59 UTC, the
  same boundary the ledger uses for end-of-day reconciliation (answered by the product owner).

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Stop an account sending more than its daily limit (Priority: P1)

A fraud analyst needs a cap on how much can leave an account in one day. When a payment would take the
account's completed outbound payments for the day over its tier's limit, the service rejects it.

**Why this priority**: This is the control CR-2048 exists for (RISK-0417).

**Independent Test**: Send payments from a standard account until the next one would pass 5,000.00 in a
day, and check that it's rejected while the ones before it succeed.

**Acceptance Scenarios**:

1. **Given** a standard account that sent 4,500.00 today, **When** it submits 600.00, **Then** the
   payment is rejected with code `daily_outbound_limit_exceeded` and the detail says 500.00 remains.
2. **Given** a standard account that sent 2,500.00 today, **When** it submits 2,500.00, **Then** the
   payment completes (reaching the limit exactly is allowed).
3. **Given** a standard account that reached its limit at 23:59:59 UTC, **When** it submits 2,500.00 at
   00:00:00 UTC, **Then** the payment completes.

---

### User Story 2 - Count only money that left the account (Priority: P2)

A customer whose payment was refused, or who received money, keeps their full limit.

**Why this priority**: Without it, the limit blocks legitimate payments.

**Independent Test**: Submit a rejected payment and receive a payment, then send up to the limit.

**Acceptance Scenarios**:

1. **Given** a payment rejected today for exceeding the per-payment maximum, **When** the account sends
   5,000.00 in two payments, **Then** both complete.
2. **Given** an account that received 2,500.00 today, **When** it sends 5,000.00, **Then** the payments
   complete and a further 0.01 is rejected.

---

### User Story 3 - Retries and rule order stay predictable (Priority: P3)

A channel retrying a payment gets its original answer, and a payment that breaks several rules reports
a predictable reason.

**Why this priority**: Network retries are common, and channels map reasons to customer messages.

**Independent Test**: Retry a completed payment after the limit is reached; submit a payment that is
both over the limit and short of funds.

**Acceptance Scenarios**:

1. **Given** a payment that completed and an account now at its limit, **When** the same request is
   retried with the same idempotency key, **Then** the original result is returned with
   `Idempotent-Replayed: true`.
2. **Given** a payment over both the daily limit and the balance, **When** it's submitted, **Then** the
   reason is `daily_outbound_limit_exceeded`.

### Edge Cases

- A payment that exactly reaches the limit is allowed; one minor unit more is rejected.
- Payments at 23:59:59 UTC count toward that day; 00:00:00 UTC starts a new day.
- A replay never re-evaluates the limit.
- Concurrent submissions from one account are out of scope (CR-2048).

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: Each tier MUST have a daily outbound limit in settings, defaulting to standard 5,000.00,
  premium 25,000.00, and business 100,000.00, changeable without a code change.
- **FR-002**: The service MUST reject a payment when the account's completed outbound payments for the
  current UTC day plus the payment amount exceed the tier's limit, and MUST allow it when they equal the
  limit.
- **FR-003**: Only completed payments the account sent in the current UTC day MUST count; rejected
  payments and payments received MUST NOT.
- **FR-004**: A daily-limit rejection MUST be a 422 problem with code `daily_outbound_limit_exceeded`
  whose detail states the amount remaining today, and MUST be stored and audited like other
  rejections.
- **FR-005**: A replay of an earlier request (same key and body) MUST return the stored result without
  evaluating the limit.
- **FR-006**: When several rules fail, the daily limit MUST be reported after the per-payment maximum
  and before insufficient funds.

### Key Entities

- **Tier policy**: the limits for one tier; gains the daily outbound limit.
- **Payment**: unchanged; its status and creation time determine what counts.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: No account can complete more than its tier's limit in outbound payments in one UTC day.
- **SC-002**: 100% of daily-limit rejections appear in the audit trail with their code.
- **SC-003**: Operations can change a tier's limit with a configuration change and a restart.

## Assumptions

- Each account holds one currency, so the limit is in the account's currency.
- Current volumes allow the total to be computed per request from stored payments.
