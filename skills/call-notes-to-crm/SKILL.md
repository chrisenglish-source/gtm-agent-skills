---
name: call-notes-to-crm
description: "Turns call notes or a Gong recap into a Salesforce update on standard Lead, Contact, Account, Task, Event, and Opportunity fields. Use when the user pastes notes and wants CRM fields, a call log, or a next step written for Salesforce."
license: MIT
metadata:
  author: Chris English
  version: "1.0"
---

# Call notes to Salesforce

## Instructions

Turn a call into a Salesforce update the user can apply. Map to standard fields. Where the call was silent, leave the field alone and say why.

This skill does not connect to Salesforce or to Gong. It reads what the user pastes. A sentence from a Gong AI summary is a summary. A sentence the user marks as a transcript quote can be stored as a quote.

### Guardrails

- Do not invent an amount, a close date, a stage, a probability, or a competitor.
- Do not create an Opportunity because a meeting was booked. Create one only when the user says this meeting meets the team's bar, and they want the record.
- Do not invent custom field API names. If the user gives one, use it and label it custom. Otherwise stay on standard fields.
- Propose picklist values, and mark them for confirmation. Task.Type and Lead.Status differ by org.
- If the user pastes the current field value, show current and proposed. If they do not, write "current value not provided" and propose the new value only when the call established it.
- Append to Description and to long text fields. Do not replace them.
- Never say the record was updated.

## Inputs

- Notes or a Gong recap, plus the call date, the seller, and the people on the call.
- Which Salesforce path: Lead, or Contact on an Account. If they do not say, and the person is on a named account, use Contact.
- Whether an Opportunity already exists.
- The team's rule for creating an Opportunity. If they have no rule, do not create one.
- Current field values, if the user wants a before and after.
- Any custom field API names they want used.

## Steps

1. Split the notes into: summary, pain in their words, people, current process, impact, next step, and not established.
2. Keep quotes only when the paste contains the quote. Attribute a Gong summary as a summary.
3. Build the Task for the call that already happened.
4. Build an Event only when a day and time were agreed. You may set the end time from a stated duration. Label that end time as derived from the duration.
5. Update Contact or Lead fields only with values the buyer stated or the user already verified.
6. Update the Account description only with a dated fact that is new. Show it as an append.
7. Touch Opportunity fields only when a record exists or the user approved creation. NextStep can be set from an agreed action. Amount and CloseDate stay blank unless a figure or a date was stated.
8. List every field you are not changing, with the reason.

## Output

```text
Path:
Opportunity decision:

Task
- Field: proposed value. Confirm picklist: yes | no

Event
- Field: proposed value. Or "no time was agreed".

Contact or Lead
- Field: proposed value. Current: ...

Account
- Append to Description: ...

Opportunity
- Field: proposed value. Or "no opportunity".

Do not change
- Field. Reason.

Manager summary
- Five lines.

Not established
- ...
```

Use these standard fields when they fit.

| Need | Object | Fields |
| --- | --- | --- |
| Log the call | Task | Subject, Type, Status, ActivityDate, WhoId, WhatId, Description |
| Book the meeting | Event | Subject, StartDateTime, EndDateTime, WhoId, WhatId, Description |
| The person | Contact or Lead | Title, Phone, Email, Company, Status |
| The company | Account | Description |
| The deal | Opportunity | NextStep, CloseDate, Amount, StageName, Description |

## Example

Example only. The companies and people are fictional. Every figure is illustrative.

Notes pasted by the user from the 25 Nov 2026 call. 22 minutes. Jordan Hale with Maya Chen. The user said these lines are Maya's words.

"My branch leads rebuild the day in Excel before 8. When two techs get the same job, Luis hears about it, not me."

Also in the paste.

- Current process: Excel and a shared inbox. She named no vendor.
- Scope: North Texas is the loudest. She thinks other branches "do something similar" and she has not audited them.
- Impact: no dollar figure. She estimates two techs on the same job "a few times a week" in the branches she hears about.
- People: budget decisions sit with her and Helen Cho. Luis Ortega should attend. Andre Walsh would review security if they look at software. Procurement was not discussed.
- Next step: a 30 minute working session with Luis on 9 Dec 2026 at 10:00 AM Central. Priya Shah, the AE, will lead. Jordan stays for the first 5 minutes.
- User rule for this team: do not create an Opportunity until the AE accepts the working session. Priya has not accepted yet.
- Current Contact.Title was not provided. No new phone or email was given.

```text
Path: Contact Maya Chen on Account Ashford Facilities
Opportunity decision: do not create one. The meeting is set. The AE has not accepted it. Under the user's rule this is not an Opportunity yet.

Task
- Subject: Call: Maya Chen, morning schedule
- Type: Call. Confirm picklist: yes
- Status: Completed. Confirm picklist: yes
- ActivityDate: 2026-11-25
- WhoId: Maya Chen
- WhatId: Ashford Facilities (Account). No Opportunity to attach
- Description:
  Summary: Maya described how North Texas branch leads build the day.
  Pain, in their words: "My branch leads rebuild the day in Excel before 8. When two techs get the same job, Luis hears about it, not me."
  People: Maya and Helen Cho on budget (her statement). Luis Ortega to attend the next session. Andre Walsh for a security look if they review software.
  Current process: Excel and a shared inbox. No vendor named.
  Impact: not a dollar figure. Her estimate is "a few times a week" where she hears about it.
  Next step: 30 minutes on 9 Dec 2026 at 10:00 AM Central with Maya and Luis. Priya Shah leads. Jordan stays 5 minutes. AE has not accepted yet.
  Not established: price, contract, competitor, close date, amount, procurement, whether branches outside North Texas work the same way.

Event
- Subject: Ashford working session, dispatch schedule
- StartDateTime: 2026-12-09 10:00 America/Chicago
- EndDateTime: 2026-12-09 10:30 America/Chicago. Derived from the stated 30 minute duration. She did not say 10:30.
- WhoId: Maya Chen. Add Luis Ortega when he has a Contact
- WhatId: Ashford Facilities
- Description: Priya Shah to lead. Jordan Hale drops after 5 minutes. Purpose: Luis walks through how the day is built.

Contact
- Title: VP of Operations. Current: not provided. Confirm before writing over an existing title.
- Phone: do not change. None given.
- Email: do not change. None given.

Account
- Append to Description: "2026-11-25, call with Maya Chen: North Texas branch leads rebuild the morning in Excel. She has not audited the other branches. Budget, in her words, sits with her and Helen Cho."

Opportunity
- No opportunity.

Do not change
- Opportunity.Amount, CloseDate, StageName. No record, and the call did not establish them.
- Lead fields. She is a Contact on a named account.
- Any custom field. No API names were supplied.

Manager summary
- Maya took a 22 minute call and described an Excel morning schedule in North Texas.
- She named Luis as the person who hears about double booked techs, and she wants him on a 9 Dec working session.
- She placed budget with herself and Helen Cho. That is her statement. The buying process is still unconfirmed.
- No amount, no close date, no vendor, no procurement.
- Do not open an Opportunity until Priya accepts the session.

Not established
- Company-wide process, dollar impact, price, contract, competitor, close date, procurement.
```

## Related

The AE narrative for 9 Dec is `bdr-ae-handoff`. Deal risk across the book is `pipeline-hygiene`.
