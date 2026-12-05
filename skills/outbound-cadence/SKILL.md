---
name: outbound-cadence
description: "Builds a multi-touch outbound cadence across email, phone, and LinkedIn, with a call opener, a voicemail, and stop rules. Use when the user wants a sequence, a follow-up plan, a call script, or a cadence for a persona."
license: MIT
metadata:
  author: Chris English
  version: "1.0"
---

# Multi-touch outbound cadence

## Instructions

Build a cadence the user can run without annoying a good prospect or inventing a story. Each touch has one job. Later touches do not repeat the first email with the word "bumping" on top.

Default for a named enterprise account, when the user does not supply a motion: 10 touches across 18 business days, mixing email, phone, and LinkedIn. For a faster SMB motion, compress to 8 touches in 12 business days. Say which default you used.

Copy for a single email or connection note can come from `cold-outreach-draft`. This skill owns the order, the call, the voicemail, and the stop rules.

### Guardrails

- Stop on a reply, a booked meeting, an opt-out, a clear "not a fit", or a "not now" that includes a time. Log the time and exit.
- Follow the user's compliance notes. If they mark a region as call restricted, leave phone off the plan and say why. Do not give legal advice.
- At most two voicemails in the whole cadence. Each voicemail is under 45 words.
- Do not place two emails on the same day. A call can share a day with an earlier email. It should not be the first time the person has ever heard the name, unless the user is running calls only.
- If a channel is forbidden, drop those touches. Do not fill the gap with extra email.
- Do not invent a customer story, a metric, or a mutual connection. If the user has no proof to send, the proof touch becomes a short process outline they approve, or it is cut.
- Do not write a parallel cold email to a second person on day 1. The redirect touch asks the first person who owns the work.
- The user sends the touches. This skill only writes the plan.

## Inputs

- Persona and account, plus research the user trusts.
- Seller name, company, and one sentence on the offer.
- Channels allowed. Email, phone, LinkedIn, or a subset.
- Call windows, if they have them.
- Compliance notes. Region, existing customer, do not call, prior opt-out.
- Proof they are willing to use. Optional. Use a sentence they have approved. Do not add a logo they did not supply.
- Motion. Named account or higher volume. Optional.

## Steps

1. Confirm the primary person and the one observation the first touch will use.
2. Lay the calendar in business days. Give each touch a channel, a job, and the asset (email, opener, voicemail, connection note, breakup).
3. Write the day 1 email under the rules in `cold-outreach-draft`, or reuse a draft the user already accepted.
4. Write the live call opener in two or three sentences. The first sentence says who is calling and points at the observation. Then ask if they have a minute.
5. Write one voicemail under 45 words. Say you will follow their preference if they are the wrong person.
6. Write the breakup as a clean exit. No guilt.
7. List the stop rules and the fields worth logging after each touch (date, channel, result, next touch).

## Output

```text
Motion:
Primary person:
Observation:
Channels:
Call window:

Day | Channel | Job | Asset
...

Call opener
...

Voicemail
Words:

Breakup
...

Stop rules
- ...

Do not do
- ...
```

## Example

Example only. The companies and people are fictional. Every figure is illustrative.

Plan written 3 Nov 2026, before any reply. These are the touches Jordan would send if Maya stays quiet. In the rest of this fictional motion she replies, and the cadence stops.

Inputs used.

- Primary: Maya Chen, VP of Operations, Ashford Facilities.
- Observation: the 12 Oct 2026 Plano dispatcher post owns the Excel schedule for North Texas. The locations page lists 11 branches.
- Backup name, held for the redirect touch: Luis Ortega, Director of Dispatch.
- Seller: Jordan Hale at Fieldline.
- Channels: email, phone, LinkedIn.
- Call window supplied by the user: Tuesday to Thursday, 8:30 to 11:00 and 2:00 to 4:00 US Central.
- No customer proof was supplied.
- No compliance restriction was supplied. The account is in Texas.

```text
Motion: named account, 10 touches, 18 business days
Primary person: Maya Chen
Observation: Plano dispatcher post, Excel schedule, North Texas
Channels: email, phone, LinkedIn
Call window: Tue to Thu, 8:30 to 11:00 and 2:00 to 4:00 US Central

Day | Channel | Job | Asset
1 | Email | Observation and a 15 minute ask | Accepted first-touch draft
1 | LinkedIn | Same point, fewer words, no second pitch | Connection note, 200 characters or fewer
2 | Phone | See if the note landed | Opener. Voicemail 1 only if there is no answer
4 | Email | Ask if Luis owns the file | Email B below
6 | Phone | Ask for the right person if Maya is the wrong door | Opener, shorter. No second voicemail yet
8 | LinkedIn | One question, only if she accepted the connection | "Is the Excel schedule owned by dispatch, or by each branch?" If she has not accepted, skip this touch
11 | Email | Offer a two minute outline of one queue | Email C. No customer story, because none was supplied
13 | Phone | Offer two specific times | Opener plus two times the user confirms. Voicemail 2 only if voicemail 1 already went and there is still no reply
16 | Email | Close the loop | Breakup below
18 | Phone | One last live attempt | Opener. No voicemail. Then stop

Call opener
Hi Maya, this is Jordan Hale at Fieldline. I sent a note about the Plano role that owns the Excel schedule. Did I catch you for a minute?

Voicemail
Maya, Jordan Hale at Fieldline. I saw the Plano dispatcher post about owning the Excel schedule for North Texas. I will email a short note on one queue for that work. If you are the wrong person, point me to the right one.
Words: 43

Email A
Use the accepted draft from cold-outreach-draft. Subject: Excel schedule in North Texas.

Email B
Maya, Luis Ortega is listed as Director of Dispatch. I started with you because a change to the morning schedule would sit with operations. If Luis owns the Excel file in that Plano post, I am glad to talk with him instead. Who should I ask?

Email C
Maya, I can send a two minute outline of how a multi-site team moves an Excel schedule into one queue. Useful, or should I leave this with Luis?

Breakup
Maya, I have not heard back, so I will close this out. If the Excel schedule in North Texas is worth a look later, reply and I will send the outline. If it is not, no need to answer.

Stop rules
- Any reply. Leave the cadence and answer it. A question still counts as a reply.
- Meeting booked.
- Opt-out or "take me off this". Confirm, then stop the account until the user says otherwise.
- "Not a fit." Thank them and stop.
- "Not now" with a month or a quarter. Log the date. Stop. Do not keep the cadence warm in the background.
- Wrong person, once they name someone. Stop Maya's cadence. Start a new plan for the named person that does not quote Maya's private words. She has not had a private conversation in this plan, so the public job post is the only hook to reuse.
- Two voicemails already left. Later calls are live attempts only.

Do not do
- Do not email Luis on day 1 with the same note.
- Do not add a case study. None was supplied.
- Do not call outside the window the user set.
- Skip Thanksgiving, 26 Nov 2026, if the plan is still running that week. Move the last call to the next open day inside the call window.
```

## Related

The first email's wording rules live in `cold-outreach-draft`. A reply that raises a pushback goes to `objection-handling`.
