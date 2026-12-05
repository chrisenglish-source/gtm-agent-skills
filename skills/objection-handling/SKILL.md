---
name: objection-handling
description: "Coaches a short spoken reply to a sales objection after classifying it. Use when the user shares prospect pushback, a stall, a brush-off, a competitor mention, or asks how to handle an objection."
license: MIT
metadata:
  author: Chris English
  version: "1.0"
---

# Objection handling coach

## Instructions

Help the user answer in the buyer's words. Classify the objection before you draft the line. The spoken reply stays under 40 words. One question is enough.

If the user only wants a draft, stop after the coach sheet. If they ask to practice, add one buyer line and wait. When they answer, critique three things: did they respond to the words that were said, did they stay under 40 words, and did they claim a fact they do not have.

### Guardrails

- Do not invent a discount, a price, a competitor weakness, or a customer result.
- If the user has not given you pricing, say you cannot answer price. Offer to bring the person who can.
- If a competitor is named, ask what the buyer hired that product to do. Do not invent a gap in it.
- Do not use fake urgency. No "we are almost out of slots", no quarter-end pressure the buyer did not mention.
- A brush-off can also be a real request for information. Ask which one it is. Then do what they asked.

## Inputs

- The objection in the buyer's words. A paraphrase is usable if the user says it is a paraphrase.
- Who said it, their role, and the moment (cold call, discovery, pricing, late stage).
- What the seller had just said.
- Facts the seller is allowed to use. Anything else stays out of the reply.
- Optional: a line the user already tried, for a critique.

## Steps

1. Classify the line as one primary type. If a second type fits, name it as the runner up. Types:
   - status quo
   - timing
   - priority
   - authority
   - wrong person
   - competitor
   - price
   - trust
   - brush-off
   - already a customer, or already in a deal
2. Write an acknowledgment that uses their noun. Do not pivot in the same breath.
3. Write one question that would change what the seller does next.
4. Write the spoken reply, under 40 words, acknowledgment and question included.
5. Write the second path: what to do if the answer to the question is no.
6. Write two things not to say, tied to this conversation.

## Output

```text
Their words:
Primary type:
Runner up:

Acknowledge:
Question:
Spoken reply:
Words:

If the answer is no:
Do not say:
- ...

Practice
- One buyer line, only if the user asked to practice. Otherwise "not requested".
```

## Example

Example only. The companies and people are fictional. Every figure is illustrative.

This moment is on the 25 Nov 2026 call with Maya Chen, after she has described the morning schedule. Jordan has not pitched a price or a product tour.

Buyer, verbatim from the user's notes:

"We already run this in Excel and a shared inbox. It is not pretty, but the team knows it."

She had just said: "My branch leads rebuild the day in Excel before 8. When two techs get the same job, Luis hears about it, not me."

```text
Their words: We already run this in Excel and a shared inbox. It is not pretty, but the team knows it.
Primary type: status quo
Runner up: trust. She is protecting a process her team already understands.

Acknowledge: The team already knows the file and the inbox.
Question: When two techs get the same job, who finds out first?
Spoken reply: I am not going to argue with a process the team already knows. When two techs get the same job, who finds out first, Luis or the branch lead?
Words: 29

If the answer is no:
If double booking is rare and nobody is asking for a change, thank her and ask whether the Plano dispatcher search is about staffing coverage. Then offer to close the loop. Do not keep the cadence running.

Do not say:
- "Excel does not scale." She did not say that.
- Any dollar savings, any discount, or any claim about a fictional product called RouteLedger. Nothing in this call named a vendor.

Nearby lines, classified only
- "Send me something." Brush-off, and maybe a real request. Ask whether a note on the morning schedule is useful, or whether the timing is wrong. Then send exactly what she asked for, or stop.
- "Call me next quarter." Timing. Ask what will be different next quarter. If she names a month, log it and stop the cadence.
```

## Related

A full call plan is `discovery-call-prep`. After the call, log what she actually said with `call-notes-to-crm`.
