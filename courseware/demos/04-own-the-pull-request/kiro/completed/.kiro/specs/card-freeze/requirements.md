# Requirements Document

## Introduction

CR-311 lets a servicing agent freeze a card temporarily instead of closing it. While frozen, every
authorization is declined with `card_frozen`; unfreezing restores normal decisions. The change touches
the `Card` model, the authorization rules, `CardService`, and the cards router.

## Glossary

- **Cards_Service**: the service in this repository.
- **Agent**: a servicing agent calling through the servicing app; identified by `X-Actor`.
- **Freeze_Reason**: one of `suspected_fraud`, `misplaced`, `customer_request`.
- **Frozen_Card**: a card whose status is `frozen`.

## Requirements

### Requirement 1: Freeze a card

**User Story:** As an Agent, I want to freeze an active card with a reason, so that it can't be used
while the customer looks for it.

#### Acceptance Criteria

1. WHEN an Agent freezes an active card with a Freeze_Reason, THE Cards_Service SHALL set its status to
   `frozen`, store the reason, and return the card.
2. IF the reason is missing or isn't a Freeze_Reason, THEN THE Cards_Service SHALL reject the request
   with status 400.

### Requirement 2: Decline while frozen

**User Story:** As the card network gateway, I want a frozen card's purchases declined with a clear
code, so that the merchant and customer see why.

#### Acceptance Criteria

1. WHILE a card is a Frozen_Card, THE Cards_Service SHALL decline every authorization with
   `card_frozen` and the reason "The card is frozen."

### Requirement 3: Unfreeze a card

**User Story:** As an Agent, I want to unfreeze a card, so that the customer can use it again.

#### Acceptance Criteria

1. WHEN an Agent unfreezes a Frozen_Card, THE Cards_Service SHALL set its status to `active` and clear
   the reason.

### Requirement 4: Refuse invalid state changes

**User Story:** As an Agent, I want a clear refusal when a card's state doesn't allow the change, so
that I know what to do instead.

#### Acceptance Criteria

1. IF an Agent freezes a closed card, THEN THE Cards_Service SHALL respond with 409 `card_closed`.
2. IF an Agent freezes a Frozen_Card, THEN THE Cards_Service SHALL respond with 409
   `card_already_frozen`.
3. IF an Agent unfreezes a card that isn't frozen, THEN THE Cards_Service SHALL respond with 409
   `card_not_frozen`.
4. WHEN an Agent closes a Frozen_Card, THE Cards_Service SHALL close it and clear the reason.

### Requirement 5: Audit

**User Story:** As fraud operations, I want every freeze and unfreeze in the audit trail, so that we
can reconstruct who changed the card and why.

#### Acceptance Criteria

1. WHEN a card is frozen or unfrozen, THE Cards_Service SHALL record `card.frozen` with the reason, or
   `card.unfrozen` with the reason the card was frozen, with the Agent, in the same transaction.

Clarification (product owner): any caller may unfreeze for now; fraud-only unfreeze is CR-318.
