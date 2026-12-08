"""CR-311: freezing and unfreezing a card, tested through the API.

CRD-2001 is an active classic USD card; CRD-2005 is closed.
"""

from fastapi.testclient import TestClient

from tests.support import authorization_body

AGENT = {"X-Actor": "agent-31"}


def freeze(client: TestClient, card_id: str = "CRD-2001", reason: str = "misplaced"):
    return client.post(f"/cards/{card_id}/freeze", json={"reason": reason}, headers=AGENT)


def authorize(client: TestClient, card_id: str = "CRD-2001"):
    return client.post(f"/cards/{card_id}/authorizations", json=authorization_body())


def test_freezing_an_active_card(client: TestClient) -> None:
    response = freeze(client)

    assert response.status_code == 200
    assert response.json()["status"] == "frozen"
    assert response.json()["frozen_reason"] == "misplaced"


def test_a_frozen_card_declines_with_card_frozen(client: TestClient) -> None:
    freeze(client)

    response = authorize(client)

    assert response.status_code == 200
    assert response.json()["approved"] is False
    assert response.json()["decline_code"] == "card_frozen"
    assert response.json()["decline_reason"] == "The card is frozen."


def test_unfreezing_restores_approvals(client: TestClient) -> None:
    freeze(client)

    response = client.post("/cards/CRD-2001/unfreeze", headers=AGENT)

    assert response.status_code == 200
    assert response.json()["status"] == "active"
    assert response.json()["frozen_reason"] is None
    assert authorize(client).json()["approved"] is True


def test_a_reason_is_required_and_must_be_known(client: TestClient) -> None:
    missing = client.post("/cards/CRD-2001/freeze", json={}, headers=AGENT)
    unknown = freeze(client, reason="vacation")

    assert missing.status_code == 400
    assert unknown.status_code == 400


def test_a_closed_card_cant_be_frozen(client: TestClient) -> None:
    response = freeze(client, "CRD-2005")

    assert response.status_code == 409
    assert response.json()["code"] == "card_closed"


def test_freezing_twice_is_a_conflict(client: TestClient) -> None:
    freeze(client)

    response = freeze(client)

    assert response.status_code == 409
    assert response.json()["code"] == "card_already_frozen"


def test_unfreezing_an_active_card_is_a_conflict(client: TestClient) -> None:
    response = client.post("/cards/CRD-2001/unfreeze", headers=AGENT)

    assert response.status_code == 409
    assert response.json()["code"] == "card_not_frozen"


def test_a_frozen_card_can_be_closed(client: TestClient) -> None:
    freeze(client)

    response = client.post("/cards/CRD-2001/close", headers=AGENT)

    assert response.status_code == 200
    assert response.json()["status"] == "closed"
    assert response.json()["frozen_reason"] is None


def test_freeze_and_unfreeze_are_audited(client: TestClient) -> None:
    freeze(client, reason="suspected_fraud")
    client.post("/cards/CRD-2001/unfreeze", headers=AGENT)

    events = client.get("/audit-events", params={"entity_id": "CRD-2001"}).json()

    assert [(e["action"], e["actor"]) for e in events] == [
        ("card.frozen", "agent-31"),
        ("card.unfrozen", "agent-31"),
    ]
    assert events[0]["details"] == {"reason": "suspected_fraud"}
