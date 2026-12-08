"""CR-2048: the daily outbound transfer limit, tested through the API.

Default limits: standard 5,000.00 and premium 25,000.00 per UTC day. ACC-1001 is a standard USD
account holding 12,000.00; ACC-1003 is a premium USD account holding 50,000.00. The clock starts at
2026-03-16 14:30 UTC.
"""

from datetime import UTC, datetime

from fastapi.testclient import TestClient
from httpx import Response

from tests.support import FrozenClock, payment_body


def pay(
    client: TestClient,
    key: str,
    amount_minor: int,
    debtor: str = "ACC-1001",
    creditor: str = "ACC-1002",
) -> Response:
    return client.post(
        "/payments",
        json=payment_body(
            debtor_account_id=debtor, creditor_account_id=creditor, amount_minor=amount_minor
        ),
        headers={"Idempotency-Key": key, "X-Actor": "teller-17"},
    )


def test_payments_that_reach_the_limit_exactly_are_allowed(client: TestClient) -> None:
    assert pay(client, "d-1", 250_000).status_code == 201
    assert pay(client, "d-2", 250_000).status_code == 201


def test_a_payment_over_the_limit_is_rejected_with_what_remains(client: TestClient) -> None:
    pay(client, "d-1", 250_000)
    pay(client, "d-2", 200_000)

    response = pay(client, "d-3", 60_000)

    assert response.status_code == 422
    problem = response.json()
    assert problem["code"] == "daily_outbound_limit_exceeded"
    assert problem["type"] == "https://problems.payments.example/daily-outbound-limit-exceeded"
    assert problem["title"] == "Daily outbound limit exceeded"
    assert "500.00 USD remains today" in problem["detail"]
    stored = client.get(f"/payments/{problem['payment_id']}").json()
    assert stored["status"] == "rejected"
    assert stored["rejection_code"] == "daily_outbound_limit_exceeded"


def test_rejected_payments_do_not_count(client: TestClient) -> None:
    assert pay(client, "d-1", 260_000).status_code == 422  # over the per-payment maximum
    assert pay(client, "d-2", 250_000).status_code == 201

    assert pay(client, "d-3", 250_000).status_code == 201


def test_incoming_payments_do_not_count(client: TestClient) -> None:
    pay(client, "in-1", 250_000, debtor="ACC-1002", creditor="ACC-1001")

    assert pay(client, "d-1", 250_000).status_code == 201
    assert pay(client, "d-2", 250_000).status_code == 201
    assert pay(client, "d-3", 1).status_code == 422


def test_the_limit_resets_at_midnight_utc(client: TestClient, clock: FrozenClock) -> None:
    clock.set(datetime(2026, 3, 16, 23, 59, 59, tzinfo=UTC))
    pay(client, "d-1", 250_000)
    pay(client, "d-2", 250_000)
    assert pay(client, "d-3", 1).status_code == 422

    clock.set(datetime(2026, 3, 17, 0, 0, tzinfo=UTC))

    assert pay(client, "d-4", 250_000).status_code == 201


def test_a_replay_of_an_earlier_payment_still_succeeds(client: TestClient) -> None:
    first = pay(client, "d-1", 250_000)
    pay(client, "d-2", 250_000)

    replay = pay(client, "d-1", 250_000)

    assert replay.status_code == 200
    assert replay.headers["Idempotent-Replayed"] == "true"
    assert replay.json() == first.json()


def test_each_tier_has_its_own_limit(client: TestClient) -> None:
    assert pay(client, "p-1", 1_000_000, debtor="ACC-1003").status_code == 201
    assert pay(client, "p-2", 1_000_000, debtor="ACC-1003").status_code == 201

    assert pay(client, "p-3", 1_000_000, debtor="ACC-1003").status_code == 422
    assert pay(client, "p-4", 500_000, debtor="ACC-1003").status_code == 201


def test_the_rejection_is_audited(client: TestClient) -> None:
    pay(client, "d-1", 250_000)
    pay(client, "d-2", 250_000)
    rejected = pay(client, "d-3", 1).json()

    events = client.get("/audit-events", params={"entity_id": rejected["payment_id"]}).json()

    assert [(e["action"], e["details"]["rejection_code"]) for e in events] == [
        ("payment.rejected", "daily_outbound_limit_exceeded")
    ]
    assert events[0]["actor"] == "teller-17"
