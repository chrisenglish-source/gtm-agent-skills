---
name: buying-committee-map
description: "Maps a B2B buying committee: economic buyer, champion, users, technical reviewers, procurement, and blockers. Use when the user asks who is involved in a deal, where coverage is thin, or how to reach the next person without inventing an org chart."
license: MIT
metadata:
  author: Chris English
  version: "1.0"
---

# Buying committee map

## Instructions

Map the people who can move, block, or use a deal. Keep every person in one of three states: confirmed by a conversation or a record, named on a page the user pasted, or a role you still need to find.

A title is not a confirmed role in the deal. "VP of Operations" supports a hypothesis that this person could be the economic buyer. It does not prove they own the budget.

### Guardrails

- Do not invent people, reporting lines, or personal motivations.
- Do not quote a private call when writing to someone who was not in the room. A later note may use public facts and public titles. It may use private comments only when the speaker agreed they can be shared.
- If the user has a live champion who asked to make the introduction, follow that path. Do not cold contact their colleague the same day.
- Do not score ICP fit here. Point that work to `icp-account-research`.

## Inputs

- Account name and any fit notes the user already trusts.
- People the user knows. For each one: name, title, source, relationship (none, aware, met, champion), and any quote about their role.
- Deal stage, if one exists. Early research and a late opportunity need different maps.
- Anything the user has been told about budget, security review, legal, or procurement.

## Steps

1. List only people present in the input. Give each person a deal role hypothesis and a state: Confirmed or Hypothesis.
2. Use this role set. Leave a role empty when the match is weak.
   - Economic buyer. Can say yes to the budget.
   - Champion. Wants the change and will spend internal capital.
   - User. Lives with the workflow.
   - Technical reviewer. Security, IT, or systems.
   - Procurement or legal. Paper, vendor review, or contract.
   - Blocker. Has a reason to keep the current way. Name the reason only if it was stated.
3. Mark coverage with one label.
   - Unworked. Names or roles only. No live conversation.
   - Single threaded. One live relationship.
   - Partial. Two or more live relationships, and at least one required role is still missing.
   - Covered. Economic buyer and a user or champion are both live, and no stated blocker is unaddressed. Rare this early. Use it only when the notes support it.
4. Name the next person to involve, the reason, and the path (the current contact introduces them, or a new note that uses public facts only).
5. List roles that are still blank.

## Output

```text
Account:
Stage:
Coverage: Unworked | Single threaded | Partial | Covered

People
- Name, title. Role hypothesis. State: Confirmed | Hypothesis. Source. Relationship. What they likely need to see, or "unknown".

Missing roles
- Role. Why it matters on this deal. Smallest way to find them.

Next move
- Who, path, and what not to reveal.

Open questions
- ...
```

## Example

Example only. The companies and people are fictional. Every figure is illustrative.

This map sits after the Ashford account brief. The user has now pasted a leadership page. No one has been contacted.

Added packet.

- Leadership page: Maya Chen, VP of Operations. Luis Ortega, Director of Dispatch. Helen Cho, CFO. Andre Walsh, IT Manager.
- No CRM activity. No conversations.

```text
Account: Ashford Facilities
Stage: research, before first touch
Coverage: Unworked

People
- Maya Chen, VP of Operations. Economic buyer hypothesis. State: Hypothesis. Source: leadership page. Relationship: none. What she needs to see: unknown.
- Luis Ortega, Director of Dispatch. User hypothesis. State: Hypothesis. Source: leadership page. Relationship: none. What he needs to see: unknown.
- Helen Cho, CFO. Budget partner hypothesis. State: Hypothesis. Source: leadership page. Relationship: none. Do not contact first.
- Andre Walsh, IT Manager. Technical reviewer hypothesis. State: Hypothesis. Source: leadership page. Relationship: none. Do not contact first.

Missing roles
- Champion. Nobody has shown they want a change.
- Branch manager or dispatcher who touches the Excel file named in the 12 Oct 2026 job post.
- Procurement or legal. Not mentioned. Leave blank until a conversation says vendor review exists.
- Whoever the new dispatcher reports to. The packet does not say. It may be Luis. Mark that as unknown.

Next move
- Write to Maya Chen only. A change in how branches schedule work needs operations leadership, and the public job post is a relevant reason to ask.
- Do not also cold email Luis the same day. Ask Maya, in that note, whether Luis owns the file.
- Helen and Andre stay off the first touch.

Open questions
- Is there a CRM contact with a direct phone or a past activity?
- Has anyone at Fieldline spoken with Ashford before?
```

## Related

The first note is `cold-outreach-draft`. After a live call, update this map before `bdr-ae-handoff`.
