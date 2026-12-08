# Feature Specification: Freeze and unfreeze a card

**Feature Branch**: `001-card-freeze`

**Created**: 2026-11-17

**Status**: Approved

**Input**: User description: "CR-311: Freeze and unfreeze a card"

## Clarifications

### Session 2026-11-17

- Q: Who may unfreeze a card frozen for suspected fraud? → A: Any caller for now; fraud-only unfreeze
  is a later change (CR-318).

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Freeze a misplaced card (Priority: P1)

A servicing agent freezes a customer's card with a reason, and every purchase is declined until it's
unfrozen.

**Why this priority**: It replaces an unnecessary close-and-reissue.

**Independent Test**: Freeze CRD-2001, attempt a purchase, and check the decline code.

**Acceptance Scenarios**:

1. **Given** an active card, **When** an agent freezes it as `misplaced`, **Then** its status is
   `frozen` with that reason.
2. **Given** a frozen card, **When** a purchase is authorized, **Then** it's declined with
   `card_frozen`.

### User Story 2 - Unfreeze a found card (Priority: P2)

**Independent Test**: Unfreeze a frozen card and approve a purchase.

**Acceptance Scenarios**:

1. **Given** a frozen card, **When** an agent unfreezes it, **Then** it's active and purchases are
   approved again.

### Edge Cases

- Freezing a closed card, freezing a frozen card, and unfreezing an active card are refused (409).
- A frozen card can still be closed.
- A missing or unknown reason is a 400.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: Agents MUST be able to freeze an active card with a reason of `suspected_fraud`,
  `misplaced`, or `customer_request`.
- **FR-002**: The service MUST decline every authorization on a frozen card with `card_frozen`.
- **FR-003**: Agents MUST be able to unfreeze a frozen card, restoring normal decisions.
- **FR-004**: The service MUST refuse, each with a 409: freezing a closed card (`card_closed`),
  freezing a frozen card (`card_already_frozen`), and unfreezing a card that isn't frozen
  (`card_not_frozen`). Closing a frozen card MUST still work.
- **FR-005**: Freezing and unfreezing MUST be audited with the agent and reason.

### Key Entities

- **Card**: gains the `frozen` status and the freeze reason.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: No authorization on a frozen card is approved.
- **SC-002**: Every freeze and unfreeze appears in the audit trail with its agent.

## Assumptions

- The servicing app shows the three reasons as fixed choices.
