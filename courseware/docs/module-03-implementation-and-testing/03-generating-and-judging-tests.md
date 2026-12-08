# Generating and Judging Tests

## Introduction

An assistant can generate a full test file in seconds, and generated tests pass easily. A test is useful only if it fails when the code is wrong, so judging a generated suite means checking what each test asserts and then breaking the code on purpose to see whether the suite notices.

[Demo 03](../../demos/03-tasks-and-implementation/) generates the CR-311 tests inside each task, in both tools. In [Activity 03](../../activities/03-tasks-and-implementation/) you break a CR-2048 rule on purpose, predict which tests will fail, and record which do.

---

## Asking for Tests from the Acceptance Criteria

Expected values come from the requirements, not from the code. An assistant that writes tests after reading only its own implementation asserts what the code does, including what it does wrong. Point it at the acceptance criteria and tell it that's where expected results come from.

Test through the API where the behavior is visible there. For CR-2048, everything a caller or an auditor can see is reachable over HTTP: the 422 problem from `POST /payments`, the stored payment from `GET /payments/{id}`, and the audit event from `GET /audit-events`. API tests keep passing when the rule's internals are refactored and fail when the behavior changes. Rule-level tests in `tests/test_payment_rules.py` cover what's easier to pin directly: the boundary arithmetic and the rule order.

Name the fixtures the suite already has, or the assistant may write its own: `client` and `clock` in `tests/conftest.py`, and `FrozenClock` and `payment_body()` in `tests/support.py`.

```text
Write tests/test_daily_limit.py for Requirements 2 to 5, through the API with the client fixture.
Take every expected value from the acceptance criteria, not from the code. Use only the seed
accounts and payment_body() from tests/support.py, and the clock fixture for time. Cover reaching
the limit exactly, one minor unit over, the reset at 00:00 UTC, rejected and incoming payments, and
the stored rejection and its audit event. Don't change anything under src/.
```

---

## What Makes a Test Meaningful

For a rule like this one, the tests need three kinds of assertion to fail when the code is wrong:

- **Outcomes:** the status, the problem's `code` and `title`, and a `detail` that states the amount remaining.
- **Boundaries:** a payment that reaches the limit exactly is allowed, and one minor unit more is rejected; 23:59:59 UTC belongs to one day and 00:00:00 UTC starts the next.
- **Side effects:** the rejected payment is stored with its rejection code, and a `payment.rejected` audit event records it (ADR 0003).

This test passes for almost any implementation that rejects something:

```python
def test_over_limit_is_rejected(client: TestClient) -> None:
    pay(client, "d-1", 250_000)
    pay(client, "d-2", 250_000)
    assert pay(client, "d-3", 1).status_code != 201
```

The version in Activity 03's solution pins the problem body and checks the stored record (`pay()` is a helper at the top of the file that posts `payment_body()` with an idempotency key):

```python
def test_a_payment_over_the_limit_is_rejected_with_what_remains(client: TestClient) -> None:
    pay(client, "d-1", 250_000)
    pay(client, "d-2", 200_000)

    response = pay(client, "d-3", 60_000)

    assert response.status_code == 422
    problem = response.json()
    assert problem["code"] == "daily_outbound_limit_exceeded"
    assert "500.00 USD remains today" in problem["detail"]
    stored = client.get(f"/payments/{problem['payment_id']}").json()
    assert stored["status"] == "rejected"
    assert stored["rejection_code"] == "daily_outbound_limit_exceeded"
```

The full test also checks `type` and `title`. The audit side effect has its own test, which filters `GET /audit-events` by the payment's ID and expects one `payment.rejected` event carrying the rejection code and the actor.

---

## Time Boundaries with FrozenClock

The `clock` fixture is a `FrozenClock` that starts at 2026-03-16 14:30 UTC and moves only when a test moves it, which makes the day boundary testable:

```python
def test_the_limit_resets_at_midnight_utc(client: TestClient, clock: FrozenClock) -> None:
    clock.set(datetime(2026, 3, 16, 23, 59, 59, tzinfo=UTC))
    pay(client, "d-1", 250_000)
    pay(client, "d-2", 250_000)
    assert pay(client, "d-3", 1).status_code == 422

    clock.set(datetime(2026, 3, 17, 0, 0, tzinfo=UTC))

    assert pay(client, "d-4", 250_000).status_code == 201
```

Watch for generated tests that read the real time or sleep. `tests/test_conventions.py` scans only `src/payments/`, so a test that builds its dates from `datetime.now()` isn't flagged; it can pass during the working day and fail when the suite runs near midnight UTC.

---

## Property-Style Cases with pytest.mark.parametrize

Asked for thorough tests, assistants often propose property-based testing, which in Python usually means adding Hypothesis. That's a new dependency, and this codebase requires an approval for each one (see [Governance: Generated Code and Dependencies](04-governance-generated-code-and-dependencies.md)). A parametrized table covers the same ground with plain pytest, and each row is one case a reviewer can check against a requirement.

The rule table in `tests/test_payment_rules.py` gained one row for the new rule (excerpt):

```python
@pytest.mark.parametrize(
    ("overrides", "code"),
    [
        ({"amount_minor": 25_001}, "amount_over_tier_maximum"),
        (
            {"amount_minor": 10_000, "debtor_outbound_today_minor": 30_001},
            "daily_outbound_limit_exceeded",
        ),
        ({"amount_minor": 20_000, "debtor_balance_minor": 19_999}, "insufficient_funds"),
    ],
)
```

To state a property over a range of inputs, stack parameters. This sketch, which isn't part of Activity 03's solution, checks that for any amount, landing on the 40,000 limit set by that file's `context()` helper passes and one minor unit more fails:

```python
@pytest.mark.parametrize("amount_minor", [1, 10_000, 25_000])
@pytest.mark.parametrize("over_by_minor", [0, 1])
def test_the_daily_limit_holds_for_any_amount(amount_minor: int, over_by_minor: int) -> None:
    sent_today = 40_000 - amount_minor + over_by_minor
    violation = first_violation(
        context(amount_minor=amount_minor, debtor_outbound_today_minor=sent_today)
    )
    if over_by_minor == 0:
        assert violation is None
    else:
        assert violation is not None
        assert violation.code == "daily_outbound_limit_exceeded"
# 6 passed
```

---

## Breaking the Code on Purpose

A passing suite shows only that the tests and the code agree. To find out whether the tests would notice a bug, make one: change one line the way a real mistake would, run the tests, expect failures, and restore the file. If every test still passes, nothing checks that line's behavior.

The first of two mutations of the finished CR-2048 code changes the comparison in `within_daily_outbound_limit`:

```python
# src/payments/services/payment_rules.py
if ctx.debtor_outbound_today_minor + ctx.amount_minor > limit:     # original
if ctx.debtor_outbound_today_minor + ctx.amount_minor >= limit:    # mutant: reaching the limit fails
```

```powershell
.venv\Scripts\python -m pytest -q
# 7 failed, 46 passed
```

Undo the change in the editor (**Ctrl+Z**, then save) and run the suite again:

```powershell
.venv\Scripts\python -m pytest -q
# 53 passed
```

Seven tests failed, including `test_payments_that_reach_the_limit_exactly_are_allowed` and the rule-level `test_reaching_the_daily_limit_exactly_is_allowed`. The second mutation removed the `Payment.status == "completed"` condition from `completed_outbound_total_minor`, so rejected payments counted toward the total. Two tests failed: `test_rejected_payments_do_not_count`, and `test_each_tier_has_its_own_limit`, in which the premium account's rejected payment would otherwise push it over the limit.

When a mutation survives, ask the assistant for the smallest test that would have caught it, with the expected value taken from the requirement, and run the mutation again. Record each mutation, the tests that failed, and any test you added in the implementation log.

---

## Checking That Existing Tests Weren't Weakened

An assistant working toward a green run can change the tests instead of the code. Read the test diff first. In a team's repository, Git shows it:

```powershell
git diff --stat main -- tests
git diff main -- tests/test_payment_rules.py
```

In the labs, read each task's test changes in the tool's diff view before you accept them.

Each changed line in an existing test file needs a reason you can trace to a task, such as a helper that builds a class the task changed. The red flags are a removed or loosened assertion, a changed expected value, a new `pytest.mark.skip` or `xfail`, and a deleted test. The count is a quick check too: the CR-2048 suite grows from 42 tests to 53, and a count that drops needs an explanation.

---

## Synthetic Data Only

Tests use the synthetic seed accounts in `src/payments/seed.py` (`ACC-1001` to `ACC-1006`, held by "Synthetic Customer 01" and so on), and `payment_body()` builds a payment between two of them. Asked for realistic data, an assistant may invent personal names, account numbers, IBANs, or card numbers; remove them. A number that passes the Luhn checksum used by card numbers, or the IBAN checksum, can trip the firm's data loss prevention (DLP) scanning, which can block the file or the push, and to an auditor it looks like customer data.

The same rule applies to prompts: never paste production records, logs, or customer identifiers into the chat as an example for the assistant. The test prompt above names the seed accounts for that reason.

---

## Summary

- Ask for tests from the acceptance criteria, through the API where the behavior is visible there, using the suite's own fixtures.
- A meaningful test fails when the code is wrong: it asserts outcomes, boundaries, and side effects such as the stored rejection and the audit event.
- Use `FrozenClock` for time boundaries, and `pytest.mark.parametrize` for property-style cases instead of a property-testing library.
- Judge the tests by breaking the code on purpose: on the finished CR-2048 code, `>` to `>=` fails seven tests and removing the status filter fails two.
- Read the test diff for weakened assertions, and use synthetic data only: the seed accounts, with no real names, account numbers, IBANs, or card numbers.
