---
name: social-calendar-audit
description: "Audit a scheduled social calendar (Typefully, Buffer, etc.): back up, classify by platform/CTA/media, fix spacing and CTA issues, re-verify, and report exact counts."
---

# Social Calendar Audit

## When to use
Checking, cleaning or bulk-editing scheduled posts across X, LinkedIn and Threads.

## Workflow
1. Pull the queue and drafts for the date range.
2. **Back up** every affected draft (JSON) before any delete or edit.
3. Classify each post: platform, scheduled time (your timezone), CTA type, media count, risk flags (wrong CTA mechanic, missing/mismatched image, fabricated claims, generic filler).
4. Apply changes (via the tool's API when the UI or CLI can't express it).
5. Re-fetch and verify the final state.
6. Run a spacing check: no posts stacked closer than your minimum gap.
7. Report: what changed, draft IDs affected, final count per platform per day, spacing result, remaining risks.

## Guardrails
Never report "done" without re-fetching. Don't publish or reschedule without approval.
