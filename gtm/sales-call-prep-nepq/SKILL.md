---
name: sales-call-prep-nepq
description: "Prep a sales or account call: pull recent activity and CRM history, then write a one-page briefing plus an NEPQ-style question track (situation, problem, consequence, solution awareness, commitment)."
---

# Sales Call Prep (NEPQ)

## When to use
Before a discovery, follow-up, renewal, or check-in call with a prospect or customer. Trigger example: `/prep {{CONTACT_NAME}}`.

## Inputs
- Contact name; calendar event for the call
- Source priority: (1) last 7 days of product/usage data and messages, (2) last ~30 days of CRM notes, call transcripts, emails, SMS, (3) older history only for baselines.

## Workflow
1. **Confirm the call**: date/time in your timezone, who attends, and the next scheduled touch.
2. **Gather recent data** (primary source first). If the primary source is unreachable, say so at the top and mark the prep as built from secondary sources.
3. **Pull CRM context**: last call's agreed actions, open commitments, deal stage, billing/renewal status.
4. **Write the briefing** (one page): wins, the main gap or "leak", risks, what changed since last call.
5. **Write the NEPQ track**:
   - Connecting/situation questions (how are things going with X).
   - Problem-awareness questions (what's not working, since when).
   - Consequence questions (what happens if nothing changes).
   - Solution-awareness questions (what would good look like).
   - Commitment questions (what are you willing to do next).
   - "Lock before hanging up": the specific next step, owner and date.
6. **Deliver outside the main chat** (email to yourself, doc, or page) so it's easy to read before the call.

## Output
Briefing + question track + the one next step to lock.

## Guardrails
Read-only. Never message the prospect from this skill. Never invent numbers; mark unknowns.
