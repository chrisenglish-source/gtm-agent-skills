---
name: pipeline-hygiene
description: "Reviews open opportunities for past close dates, stale activity, vague next steps, and thin contact coverage. Use when the user asks for pipeline hygiene, deal risk, a forecast scrub, or which deals a manager should inspect."
license: MIT
metadata:
  author: Chris English
  version: "1.0"
---

# Pipeline hygiene and deal risk

## Instructions

Review the open deals the user pasted and tell them which ones a manager should inspect. Recommend one action per deal. Do not change Salesforce.

Run only the checks the paste supports. A missing column means the check was not run. It does not mean the deal failed.

### Guardrails

- Closed Won and Closed Lost go in a separate list. Do not risk-score them as open pipeline.
- A quarter-end close date is a flag to confirm. It is not evidence that anyone did something wrong.
- A blank amount in Discovery is normal. Flag a blank amount once the stage is Proposal or later, or whatever the user calls their late stages.
- A single contact in the earliest open stage is a note. A single contact after Discovery is a finding. Use the user's stage order when they provide it. Otherwise treat anything after Discovery as later.
- Do not invent a forecast category, a manager override, or a new close date.
- Do not accuse a rep. Write the question the manager can ask.

## Inputs

- Review date.
- Stale window. Default 14 days if the user does not set one. Say which one you used.
- One row per open opportunity. Use whatever columns they have. Useful columns: account, owner, stage, amount, close date, close date source, next step, last activity, contacts.
- Stage order, if they have one.
- Names of closed stages, so you can set those rows aside.

## Steps

1. Normalize the paste into one row per deal. Note columns you do not have.
2. Set aside closed deals.
3. Apply the findings below. Overall risk is the worst finding on that deal. If there is no medium or high finding, the risk is Low.
4. High findings:
   - Open deal whose close date is before the review date.
   - Open deal whose last activity is more than the stale window before the review date, and whose next step is blank or has no date.
   - Open deal past Discovery (or past the user's early stage) with only one known contact.
5. Medium findings:
   - Next step is blank or generic. Generic includes "follow up", "check in", "touch base", and "circle back".
   - Next step describes an earlier motion than the stage. Example: stage is Proposal and the next step is "book discovery".
   - Amount is blank in Proposal or later.
   - Close date falls on the last calendar day of March, June, September, or December.
   - A source column says the close date is a rep estimate, and the stage is Proposal or later.
6. Notes, with no severity:
   - Amount is blank before Proposal.
   - Close date is a rep estimate in an early stage.
   - A second person is invited and has not been met.
7. Recommend one action: confirm the close date, replace the next step with a dated step, requalify or remove from the active forecast, add the missing person before the next stage change, or no change.
8. Roll up the counts. List high risks first.

## Output

```text
Review date:
Stale window:
Checks not run:

Deal
- Risk: High | Medium | Low
- Findings
- Note
- Action
- Question for the owner

Already closed
- ...

Rollup
- High, medium, low counts
- What the manager should open first
```

## Example

Example only. The companies and people are fictional. Every figure is illustrative.

Review date supplied by the user: 4 Dec 2026. Stale window: 14 days, so last activity on or before 19 Nov 2026 is stale. Stage order supplied: Discovery, Proposal, Negotiation. Closed stages: Closed Won, Closed Lost. None of the rows are closed.

In this fictional motion, Priya accepted the Ashford meeting after the 25 Nov handoff. The opportunity was opened with a rep-estimated close date. No buyer date has been stated.

| Account | Owner | Stage | Amount | Close | Close source | Next step | Last activity | Contacts |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Ashford Facilities | Priya Shah | Discovery | | 2027-01-20 | rep estimate | Working session with Maya Chen and Luis Ortega on 9 Dec 2026 | 2026-11-25 | Maya Chen. Luis Ortega invited, not met |
| Kestrel Packaging | Noah Grant | Discovery | | 2026-11-20 | unknown | Follow up | 2026-11-02 | Dana Voss |
| Brightlane Retail | Noah Grant | Proposal | 72000 | 2026-12-31 | unknown | Check in | 2026-11-28 | Elise Romero, Pat Alden |
| Northline Logistics | Priya Shah | Proposal | 54000 | 2027-02-15 | rep estimate | Book discovery | 2026-10-30 | Glen Porter |
| Copperline Credit Union | Noah Grant | Negotiation | 120000 | 2027-01-15 | buyer, stated 1 Dec | Legal review with their counsel on 12 Dec 2026 | 2026-12-01 | Irene Blake, Samir Adeyemi, Owen Price |

Amounts, dates, and stages above are part of the fictional paste.

```text
Review date: 4 Dec 2026
Stale window: 14 days
Checks not run: none. The paste had the columns this review uses.

Kestrel Packaging
- Risk: High
- Findings: close date 20 Nov 2026 is before the review date. Last activity 2 Nov 2026 is stale, and the next step "Follow up" has no date. The next step is also generic.
- Note: amount is blank in Discovery. One contact this early is also a note. Neither one is a finding. The past close date and the stale activity decide the risk.
- Action: requalify or remove from the active forecast.
- Question for Noah: did Dana Voss give any date after 20 Nov, or is this deal open because nobody closed the record?

Northline Logistics
- Risk: High
- Findings: last activity 30 Oct 2026 is stale, and "Book discovery" has no date. Stage is Proposal with one contact, Glen Porter. The next step also describes discovery, which is earlier than Proposal. Close date is a rep estimate in a late stage.
- Action: replace the next step with a dated step, or requalify.
- Question for Priya: why is a Proposal deal's next step "book discovery", and who besides Glen Porter is involved?

Brightlane Retail
- Risk: Medium
- Findings: next step "Check in" is generic. Close date is 31 Dec 2026, the last day of the quarter.
- Note: activity on 28 Nov is inside the window. Two contacts are listed. Amount is filled in.
- Action: confirm the close date, and replace the next step with a dated step.
- Question for Noah: is 31 Dec Elise Romero's date, and what is supposed to happen before then?

Ashford Facilities
- Risk: Low
- Findings: none.
- Note: amount is blank in Discovery. Close date is a rep estimate, which is normal at this stage. Luis Ortega is invited and has not been met. Last activity 25 Nov is inside the window. The next step names a meeting on 9 Dec.
- Action: no change.
- Question for Priya: none required. Optional: confirm Luis is actually on the 9 Dec invite.

Copperline Credit Union
- Risk: Low
- Findings: none.
- Note: buyer-stated close date, dated legal review, three contacts, activity on 1 Dec.
- Action: no change. Review on the normal cadence.
- Question for Noah: none required.

Already closed
- None in the paste.

Rollup
- High 2, Medium 1, Low 2.
- Open Kestrel and Northline first. Brightlane needs a better next step and a confirmed date. Ashford and Copperline can wait for their scheduled meetings.
```

## Related

A single meeting's notes should be cleaned up with `call-notes-to-crm` before this review. Team activity belongs in `sdr-weekly-review`.
