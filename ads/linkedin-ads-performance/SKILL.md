---
name: linkedin-ads-performance
description: "Report how LinkedIn ads are really doing: named campaign spend vs real (non-test) lead-gen form fills vs leads in the CRM, and whether the ad or the CRM handoff is the break."
---

# LinkedIn Ads Performance

## When to use
"How are the LinkedIn ads doing?", "why so few leads?", spend vs conversions.

## Workflow
1. **Campaign report**: pivot by campaign; pull impressions, clicks, spend and the campaign name field (without it you get spend with no names). Last 7 days and month to date.
2. **Count real leads two ways**: (a) CRM leads with source = LinkedIn Ads; (b) Lead Gen form responses for the live form(s). When pulling form responses, skip campaign/creative detail first if the API times out.
3. **Exclude tests**: test-lead flags, "+" email aliases, internal domains, names containing "test".
4. **Diagnose**:
   - Form fills = CRM leads but volume is tiny, CTR < 1% or CPC very high → the **ad** is the problem.
   - LinkedIn has fills the CRM lacks → the **CRM handoff/automation** is the problem.
   - Don't count cheap website clicks as Lead Gen leads.
5. Finish with: named campaign spend, real vs test fills, and the break (ad vs CRM).

## Guardrails
Read-only. No changes in Campaign Manager.
