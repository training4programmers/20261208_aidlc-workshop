# Requirements Document

## Introduction

CR-2048 adds a daily outbound transfer limit to the Payments service. Each account tier gets a limit on
how much an account may send in completed payments during one UTC calendar day. A payment that would
take the account over its limit is rejected like any other rule violation: stored, audited, and returned
as a problem response that says how much of the day's limit remains.

The change touches the existing tier policy (`config.py`), the payment rules
(`services/payment_rules.py`), `PaymentService.submit`, and the payments repository. It adds no
endpoint, table, or dependency.

## Glossary

- **Payments_Service**: the service in this repository.
- **Debtor_Account**: the account a payment is sent from.
- **Tier_Policy**: the per-tier limits in settings (`TierPolicy`).
- **Daily_Limit**: a tier's daily outbound limit, in minor units of the account's currency.
- **UTC_Day**: the UTC calendar day, 00:00:00 to 23:59:59 UTC, that contains the payment's submission
  time from the injected clock. Defined by the product owner in answer to CR-2048's open question.
- **Outbound_Total**: the sum of the Debtor_Account's completed payments sent during the current UTC_Day.

## Requirements

### Requirement 1: A daily limit for each tier

**User Story:** As an operations analyst, I want each tier to have a configurable daily outbound limit,
so that I can change the limits without a code change.

#### Acceptance Criteria

1. THE Payments_Service SHALL hold a Daily_Limit for each tier in the Tier_Policy settings, with the
   defaults standard 500000, premium 2500000, and business 10000000 minor units.
2. WHEN operations set new Tier_Policy values through the `PAYMENTS_TIERS` setting, THE
   Payments_Service SHALL apply the new Daily_Limit values after a restart.

### Requirement 2: Reject a payment that would exceed the limit

**User Story:** As a fraud analyst, I want a payment rejected when it would take the account over its
daily limit, so that a compromised account can't be drained in one day.

#### Acceptance Criteria

1. WHEN a Debtor_Account submits a payment and the Outbound_Total plus the payment amount is greater
   than the Daily_Limit, THE Payments_Service SHALL reject the payment.
2. WHEN the Outbound_Total plus the payment amount equals the Daily_Limit, THE Payments_Service SHALL
   accept the payment if every other rule passes.
3. WHEN a new UTC_Day starts, THE Payments_Service SHALL start the Outbound_Total from zero.

### Requirement 3: What counts toward the limit

**User Story:** As a customer, I want only money that actually left my account to count, so that a
refused payment or money I received doesn't use up my limit.

#### Acceptance Criteria

1. THE Payments_Service SHALL count only completed payments sent by the Debtor_Account in the current
   UTC_Day toward the Outbound_Total.
2. THE Payments_Service SHALL exclude rejected payments and payments the Debtor_Account received from
   the Outbound_Total.

### Requirement 4: The rejection response and record

**User Story:** As a channel developer, I want a daily-limit rejection to look like every other
rejection and say what remains, so that the channel can tell the customer.

#### Acceptance Criteria

1. IF a payment is rejected because of the Daily_Limit, THEN THE Payments_Service SHALL respond with
   status 422 and a problem body with code `daily_outbound_limit_exceeded`, the title "Daily outbound
   limit exceeded", and the `payment_id`.
2. IF a payment is rejected because of the Daily_Limit, THEN THE Payments_Service SHALL state in the
   problem detail the amount of the Daily_Limit that remains in the current UTC_Day.
3. IF a payment is rejected because of the Daily_Limit, THEN THE Payments_Service SHALL store it as
   rejected with code `daily_outbound_limit_exceeded` and record a `payment.rejected` audit event.

### Requirement 5: Idempotent replays are unchanged

**User Story:** As a channel developer, I want a retried payment to get its original answer, so that a
network retry never turns a success into a rejection.

#### Acceptance Criteria

1. WHEN a request repeats an earlier request's idempotency key and body, THE Payments_Service SHALL
   return the stored result without evaluating the Daily_Limit.

### Requirement 6: Which rejection is reported

**User Story:** As a channel developer, I want a predictable reason when a payment breaks several
rules, so that the customer sees the most useful one.

#### Acceptance Criteria

1. IF a payment breaks more than one rule, THEN THE Payments_Service SHALL report the first violation
   in the existing rule order, with the Daily_Limit checked after the per-payment maximum and before
   sufficient funds.
