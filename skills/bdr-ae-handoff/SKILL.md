---
name: bdr-ae-handoff
description: "Writes the meeting brief an account executive needs after a BDR sets a meeting. Use when the user asks for a handoff, a pass-off, a meeting brief, or what the AE should know before the first call."
license: MIT
metadata:
  author: Chris English
  version: "1.0"
---

# BDR to AE meeting handoff

## Instructions

Write the brief an AE can read in a few minutes and trust. The AE should know why the meeting exists, what the buyer already said, what was promised, and what nobody has asked.

Where the notes are silent, write "not asked" or "not established". A plausible answer is worse than a blank, because the AE will repeat it in front of the buyer.

### Guardrails

- Use the buyer's words for the pain. If the notes only have a summary, label it as a summary.
- List what the BDR promised. A demo, a trial, a price, or a proposal counts only if the notes say the buyer was told it would happen.
- Do not upgrade a meeting set into a sales accepted opportunity unless the user says the AE already accepted it.
- Do not add people who were not named.
- Do not write the Salesforce field table here. That is `call-notes-to-crm`.

## Inputs

- Meeting logistics. When, channel, who attends, who leads.
- Account research the user still trusts, with sources.
- Call notes from the BDR conversation.
- What the BDR told the buyer would happen.
- The team's bar for an accepted meeting, if the user wants the brief to say whether this one clears it.

## Steps

1. Write logistics first, so the AE can see the meeting without scrolling.
2. Write why the buyer took the meeting, in their words.
3. Snapshot the account with sourced facts only.
4. List people, their hypothesized role, and whether they have actually spoken.
5. Record pain, impact, current tools, and the decision path. Use "not established" where needed.
6. Separate promises from things the BDR did not discuss.
7. Suggest the first five minutes. The suggestion should use what is already known and give the unspoken person room to talk.
8. List risks to the meeting, including any promise the AE cannot keep.

## Output

```text
Logistics
Why they took the meeting
Account snapshot
People
Pain, in their words
Impact
Current process
Decision path
Promised
Not discussed
Suggested opening
Risks
Sources
```

## Example

Example only. The companies and people are fictional. Every figure is illustrative.

Written 25 Nov 2026, after Maya's call, for the session on 9 Dec. Priya has not accepted the meeting yet. Under the team's rule this becomes a sales accepted opportunity only after Priya accepts it.

```text
Logistics
- When: 9 Dec 2026, 10:00 to 10:30 AM Central. End time is derived from Maya's "30 minutes".
- Channel: not stated in the notes. Ask Jordan before the invite goes out.
- Attending: Maya Chen, Luis Ortega (invited, has not spoken to Fieldline), Priya Shah to lead, Jordan Hale for the first 5 minutes.
- Account: Ashford Facilities.

Why they took the meeting
Maya described branch leads rebuilding the day in Excel and agreed to a working session so Luis could walk through it. She did not ask for a demo.

Account snapshot
- Facilities services for offices, warehouses, and retail sites. 11 branches in Texas and Oklahoma. [website]
- 481 employees on the LinkedIn company page, undated. [LinkedIn]
- Plano dispatcher post, 12 Oct 2026, owns the Excel schedule for North Texas. [job post]

People
- Maya Chen, VP of Operations. On the 25 Nov call. She says budget sits with her and Helen Cho. Hypothesis, confirmed only as her statement.
- Luis Ortega, Director of Dispatch. Named by Maya and listed on the leadership page. Has not spoken to Fieldline.
- Helen Cho, CFO. Named by Maya as part of budget. Not met.
- Andre Walsh, IT Manager. Maya said he would review security if they look at software. Not met.

Pain, in their words
"My branch leads rebuild the day in Excel before 8. When two techs get the same job, Luis hears about it, not me."

Impact
Not established as a dollar figure. Maya estimates the double booking happens "a few times a week" in the branches she hears about. Do not repeat that as a calculated cost.

Current process
Excel and a shared inbox. No vendor named. She thinks other branches "do something similar" and she has not audited them.

Decision path
Not asked as a process. The only statement is Maya's: budget decisions sit with her and Helen Cho. Procurement was not discussed.

Promised
- A 30 minute working session on 9 Dec at 10:00 AM Central.
- Priya leads.
- Jordan stays for the first 5 minutes and drops.
- No demo, trial, price, or proposal was promised.

Not discussed
Price, contract, competitor, close date, amount, procurement, and whether the process outside North Texas matches North Texas.

Suggested opening
Priya thanks Maya, then asks Luis to walk through yesterday morning at one branch. Maya already gave her view. Luis has not. Save any screen share until Luis has described the workflow in his own words.

Risks
- Luis can disagree with Maya's picture of the problem. He has not been heard.
- The company-wide claim is Maya's assumption. She said she has not audited the other branches.
- Helen was named and has not been met.
- The channel for 9 Dec is not in the notes.
- If the invite calls this a demo, it breaks what Jordan promised.

Sources
- Jordan's 25 Nov call notes, including two lines marked as Maya's words.
- Website locations page, LinkedIn company page, 12 Oct 2026 job post, leadership page.
```

## Related

The field update for the same call is `call-notes-to-crm`. Coverage after Luis speaks should go back through `buying-committee-map`.
