---
name: aeo-lost-answer-diagnosis
description: "For each high-value AI answer where a competitor won, diagnose why (from the cited pages and fan-out searches) and turn it into an evidence-backed fix or content brief."
---

# AEO Lost-Answer Diagnosis

Based on [@notdwd's free AEO course](https://x.com/notdwd/status/2128961952403849361) and the open-source [OpenAEO](https://github.com/wespreadjam/openaeo) project. Written in our own words.

## When to use
After `aeo-buyer-question-audit`, to decide what to actually change.

## Workflow
1. Take your most valuable missed questions. For each answer, list recommended companies and **open the exact cited URLs** (not just domains).
2. **Classify the loss** (each needs a different fix):
   - Your site was cited but a competitor was recommended → fix what your cited page says about you and the evaluation criteria.
   - You were mentioned but not selected → address the stated reason.
   - You weren't considered → work on the searches, cited pages and third-party coverage that the winners have.
   - AI has a fact wrong → find the source and correct it (see `aeo-fact-check`).
   - Buyer isn't a fit → stop counting it as a loss.
3. **Every proposed action must cite a finding** (a specific answer or source). Discard actions that can't.
4. **Check the site for existing content first.** Improve a relevant page before creating a new one.
5. **Content brief** (only when a page is truly missing): buying question, fan-out searches, source URLs, what information current answers rely on, the gap you can genuinely fill. Prefer real workflow pages with product screenshots and steps over generic "why X matters" articles. For comparisons, use the criteria the AI actually uses and fill your own row completely.
6. Run a second pass over findings that produced no action.

## Output
Numbered findings → linked actions → briefs, plus a shipping log (URL + date) for measurement.
