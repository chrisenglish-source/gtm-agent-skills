---
name: win-back-roster
description: "Pick former customers worth a win-back check-in and draft unsent, non-pitchy emails from their CRM history."
---

# Win-Back Roster

## When to use
"Who should get a win-back email?" or "draft a catch-up email for these former clients."

## Inputs
- CRM status for former customers; exclude any do-not-contact status
- End date field; window (default last 6 months)

## Workflow
**Building the list**
1. Former customers only, end date set and before today, inside the window. Sort most recent first.
2. Don't build the list from "status changed to former" events (non-customers land there too) and don't send to the whole former list.
3. Gate each person: skip do-not-contact, open disputes or refunds, and anyone who already got a win-back recently. Say why each was skipped.

**Drafting**
4. Resolve each named person to exactly one CRM record. If they're actually active, use account check-in prep instead. If two records could match, stop.
5. Draft subject + body from their latest notes: a genuine check-in that references something real, not a pitch. Don't invent why they left.

## Output
Send list (with skip reasons) and unsent drafts for review.

## Guardrails
Never send from this skill.
