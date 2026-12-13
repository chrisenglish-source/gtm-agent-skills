---
name: funnel-automation-debugger
description: "Diagnose a broken lead-capture funnel (form → sheet → CRM → email tool → sequence) by tracing one real record through every step instead of guessing."
---

# Funnel Automation Debugger

## When to use
"The lead magnet didn't send", "the form submission never hit the CRM", "they're not in the sequence".

## Inputs
- One test person (email/name) and roughly when they submitted
- Access (read) to: form/sheet, CRM, email tool, automation tool (Zapier/Make/n8n) history

## Workflow
1. **Trace the actual record**, step by step:
   - Form/sheet: row exists? timestamp?
   - CRM: record created? lead vs contact? created time? source fields?
   - Email tool: subscriber exists? confirmed? tags? form? sequence state?
   - Automation history: did it fire, did a path filter skip it, did an action error?
2. **Separate the failure type**: didn't fire / path skipped / action failed / action succeeded but email automation didn't trigger / deliverability.
3. **Check common failure modes**: renamed form field, automation watching the wrong tab, path condition mismatch, existing subscriber not re-entering a sequence, unconfirmed subscriber, tag added but no automation on that tag, "add to form" not triggering the sequence, dedupe step finding an old record and skipping later actions.
4. If a system can't be queried (missing credential), say exactly which screen a human should check.

## Output
Evidence matrix (each system: yes/no/blocked + detail), the likely break, and the exact next fix.

## Guardrails
Read freely; don't change live automations without approval. Never paste secrets.
