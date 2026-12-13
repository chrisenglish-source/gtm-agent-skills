---
name: renewal-window-roster
description: "List current customers whose contract/program ends in the next N weeks so the team can work renewals before they lapse."
---

# Renewal Window Roster

## When to use
"Who's up for renewal soon?" or a weekly renewal rundown for the account team.

## Inputs
- CRM status for active customers → `{{ACTIVE_STATUS}}`
- Contract end date field (and start date if available)
- Window in weeks (default 6), your timezone

## Workflow
1. Filter active customers whose end date falls from today through today + N×7 days (inclusive).
2. For each: name, end date, days left, start date, primary contact method, CRM link.
3. Separate **data flags**: active customers whose end date is blank or already past. Fix those dates before treating them as actions.
4. Sort by days left (soonest first).
5. If asked, post one message to the account team's channel (titled with as-of date and window). Don't mix with other approval pings.

## Output
Renewal list + data-flag list.

## Guardrails
Do not contact customers from this skill unless explicitly told to.
