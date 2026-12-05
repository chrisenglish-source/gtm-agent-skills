---
name: cold-outreach-draft
description: "Drafts a short cold email and a LinkedIn opener from sourced facts, with no hype. Use when the user wants a first-touch email, a connection note, a follow-up bump, or personalized outbound copy."
license: MIT
metadata:
  author: Chris English
  version: "1.0"
---

# Cold email and LinkedIn opener

## Instructions

Draft one short email and one LinkedIn connection note. The reader should be able to see why this note is about them, and the sender should be able to check every factual sentence against a source.

Write the way a careful enterprise BDR writes. Plain words. One ask. No pitch deck in the email.

If the user wants a full sequence, hand the plan to `outbound-cadence` and keep this skill to the copy. If they only want one bump, write one bump of 40 to 60 words with a new angle.

### Guardrails

- Produce a clean draft the user could send, plus a source map. The clean draft has no bracket tags.
- Every factual claim in the source map is tied to something the user supplied. A hypothesis is labeled hypothesis and stays out of the clean draft unless the user wants it phrased as a question.
- Email body: aim for 70 to 110 words, and stay under 120. Do not count the signature.
- Subject: 3 to 7 words, specific to the account. Do not use "quick question", "touching base", "intro", or "following up".
- LinkedIn connection note: 200 characters or fewer. Different sentences than the email. Same point.
- Do not mention family, appearance, or anything off the work.
- Do not invent a mutual connection, a funding round, a quote, or a customer logo.
- Do not use these in the draft: revolutionary, seamless, cutting-edge, game-changing, unlock, synergy, leverage, delighted, excited to, "I hope this finds you well", "just bumping this", "circling back".
- Do not send the message. Hand it to the user.

## Inputs

- Who the note is to. Name, title, and account.
- Seller. Company name and one sentence on what is being sold.
- Research the user trusts. Job post, website line, leadership page, ZoomInfo export, or CRM note, each with a date if they have one.
- The ask. Default to a 15 minute conversation if the user does not name one.
- Channel limits. For example, email only, or no phone number in the signature.

## Steps

1. Pick one sourced observation. If you have several, choose the one closest to the workflow the product touches.
2. Write the subject from that observation.
3. Write the email in this order: the observation, what the sender's company does in one sentence, one ask, and a graceful redirect if this is the wrong person.
4. Write the LinkedIn note as its own sentences. Count the characters. If it is over 200, cut it.
5. Build the source map. Mark any sentence you removed because it was only a hypothesis.
6. Give one alternate subject. Do not give a second email unless the user asks.

## Output

```text
Subject:
Alternate subject:
Words in body:

Email
<clean draft, with signature>

LinkedIn note
<200 characters or fewer>
Characters:

Source map
- Sentence: source, or "no factual claim".

Left out
- Claim you refused to make, and why.

Open questions
- ...
```

## Example

Example only. The companies and people are fictional. Every figure is illustrative.

This draft sits after the committee map. The user chose Maya Chen as the first touch. Luis Ortega has not been emailed.

Inputs used.

- To: Maya Chen, VP of Operations, Ashford Facilities.
- Seller: Jordan Hale, Fieldline. Fieldline builds one queue for multi-site service teams whose dispatch still lives in a spreadsheet.
- Website: 11 branches in Texas and Oklahoma.
- Job post, 12 Oct 2026: a Plano dispatcher would own the Excel schedule and after-hours callouts for the North Texas branches.
- Leadership page: Luis Ortega, Director of Dispatch.
- Ask: 15 minutes.

```text
Subject: Excel schedule in North Texas
Alternate subject: Plano dispatcher post
Words in body: 77

Email
Maya,

Your locations page lists 11 branches in Texas and Oklahoma. The Plano dispatcher post from 12 Oct says the role owns the Excel schedule and after-hours callouts for the North Texas branches.

Fieldline builds one queue for multi-site service teams whose dispatch still lives in a spreadsheet.

Open to 15 minutes next week to see if that matches how Ashford builds the day? If someone else owns the file, I am glad to start with them.

Jordan Hale
Fieldline

LinkedIn note
Maya, the Plano dispatcher post says the role owns the Excel schedule for North Texas. I work with multi-site service teams on that handoff. Open to a short note?
Characters: 162

Source map
- 11 branches in Texas and Oklahoma: website locations page.
- Plano post, 12 Oct, Excel schedule, North Texas: job post.
- What Fieldline builds: seller sentence supplied by the user. It describes Fieldline. The only Ashford scheduling fact in this email is the Excel schedule in the job post.
- Ask and redirect: no factual claim.
- LinkedIn note: same job post. No new claim.

Left out
- "Branch leads rebuild the day by hand." That is a hypothesis. The job post says the role owns the Excel schedule. It does not say every branch rebuilds the morning by hand.
- Any claim that Luis Ortega is the buyer. His title is Director of Dispatch. He is the person to ask for if Maya does not own the file. The title does not prove he owns it.

Open questions
- Does Jordan want a phone number or a booking link under the signature?
- Is 15 minutes the right ask, or should this stop at a reply?
```

## Related

A full sequence, including the call and the stop rules, is `outbound-cadence`.
