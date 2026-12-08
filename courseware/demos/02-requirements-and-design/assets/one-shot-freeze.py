# src/cards/api/freeze.py, as one exploratory prompt ("add freeze and unfreeze to cards") wrote
# it. Compare it with the spec-driven run.
from datetime import datetime

from fastapi import APIRouter, HTTPException

from cards.api.deps import SessionDep
from cards.repositories import cards as cards_repo

router = APIRouter()


@router.post("/cards/{card_id}/freeze")
def freeze(card_id: str, session: SessionDep, reason: str = "lost"):
    card = cards_repo.get(session, card_id)
    if card is None:
        raise HTTPException(status_code=404, detail="Card not found")
    card.status = "frozen"
    card.frozen_at = datetime.now()
    session.commit()
    return {"id": card.id, "status": card.status, "reason": reason}


@router.post("/cards/{card_id}/unfreeze")
def unfreeze(card_id: str, session: SessionDep):
    card = cards_repo.get(session, card_id)
    card.status = "active"
    session.commit()
    return {"id": card.id, "status": card.status}
