---
name: signal-based-lead-finder
description: "Find in-market prospects on X/LinkedIn who are publicly describing the problem you solve, score them, and draft helpful (non-salesy) replies for human review."
---

# Signal-Based Lead Finder

## When to use
You want warm leads from people already talking about the problem you solve, instead of cold lists.

## Inputs
- ICP definition (roles, company size, industry, geography) → `{{ICP}}`
- 5-15 problem phrases your buyers actually say (their words, not your category terms)
- Competitor and influencer accounts your buyers engage with
- Where to deliver the digest (email, Slack, chat)

## Workflow
1. **Build searches.** Combine problem phrases with engagement filters (e.g. `"we keep losing deals after the demo" min_faves:5 -is:retweet`). Add searches for replies to competitor posts and "looking for a recommendation" style asks.
2. **Score every hit 0-100.**
   - ICP fit (40): title/bio matches, company size, verified/active account, location.
   - Intent (40): asking for help (15), complaining about current tool/process (10), urgency language (10), mentions budget or switching (5).
   - Timing (20): <6h = 20, <24h = 10, <48h = 5.
   - 60+ = hot lead.
3. **Draft a reply for each hot lead** using: empathy → one genuinely useful insight → light positioning (no pitch) → optional soft CTA only for very high intent. Never "DM me, I can help!" as the opener.
4. **Deliver a daily digest**: top 10 leads sorted by score, with the post link, why it scored, and the draft reply.
5. **Human sends.** Nothing is posted automatically. Log who was contacted in your CRM.

## Output
A ranked digest (markdown or message) of leads + draft replies, and a CRM log of anyone contacted.

## Guardrails
- Respect platform rate limits and terms; read-only searching, human-paced replies.
- No scraping of private data; no mass DMs.
