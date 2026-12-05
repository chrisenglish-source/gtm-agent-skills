---
name: sdr-weekly-review
description: "Builds a weekly SDR or BDR team review from dials, conversations, meetings, and sales accepted opportunities. Use when the user wants a Monday readout, rep coaching notes, SAO rate, or conversion math for the team."
license: MIT
metadata:
  author: Chris English
  version: "1.0"
---

# Weekly SDR team review

## Instructions

Build the note a front-line manager can take into the Monday meeting. Show the math. Then give each rep one strength, one focus, and one question. End with a single team theme.

Use the team's own title. The math is the same whether the team is named SDR or BDR.

This review covers activity and conversion through a sales accepted opportunity. It does not score closed revenue and it does not assign quota credit. If the user asks for revenue owned by the SDR team, ask for their definition and stop. Do not invent a credit model.

### Guardrails

- Print the fraction next to every rate. Round rates to one decimal, half up.
- If the denominator is under 10, or the user flagged PTO, ramp, or a partial week, print the fraction and the words "sample too small to judge the rate". Do not compare that rep to a target on that metric.
- Apply a target only when the user supplies it, and only to the reps the target covers.
- One prior week is enough for comparison, and only when the definitions match. Say it is one week.
- Do not rank the team from best to worst. Do not recommend a PIP, a firing, or any other HR action.
- Do not comment on personality, effort, or attitude. Comment on the fraction in front of you.
- Example figures in this skill are illustrative. Never present them as a real team's results.

## Inputs

- Week. Start date, and any holidays.
- Per rep: dials, conversations, meetings set, meetings held, sales accepted opportunities (SAOs). Optional: days worked, ramp flag, PTO.
- The user's definitions, if they differ from the defaults below.
- Targets, and which reps they cover.
- Prior week totals, optional.
- Notes the manager wants included. A ramping rep, a new list, a tool outage.

Default definitions, used only when the user does not replace them.

- Dial. An outbound call attempt.
- Conversation. A live talk with the person, or with someone who can redirect to them. Voicemail is not a conversation.
- Meeting set. The prospect accepted a meeting and it is on a calendar.
- Meeting held. The prospect showed and the meeting started. A no-show counts as a meeting set. It does not count as a meeting held.
- SAO. A sales accepted opportunity, using the user's definition.
- Connect rate. Conversations divided by dials.
- Meeting set rate. Meetings set divided by conversations.
- Hold rate. Meetings held divided by meetings set.
- SAO rate. SAOs divided by meetings held.

## Steps

1. Restate the definitions you used, including any the user replaced.
2. Total the team. Show each rate as a fraction and a percentage, unless the denominator is too small.
3. For each rep, compute the same fractions. Apply the small-sample and PTO rules before you write a focus.
4. Write one strength tied to a number, one focus tied to a number, and one 1:1 question.
5. If a prior week was supplied, add one team comparison and label it as one week.
6. Write one team theme. Prefer the constraint that coaching can change this week. More dials is the theme only when connection quality is already healthy and the user says volume is the goal.

## Output

```text
Week:
Definitions
Team
Targets, and who they cover
Reps
- Strength
- Focus
- 1:1 question
Prior week
Theme
What this review does not say
```

## Example

Example only. The companies and people are fictional. Every figure is illustrative. This is not a real team and it is not a benchmark.

Week of 30 Nov 2026. Manager: Sam Okonkwo. Six reps. The user supplied these definitions and targets.

- SAO means the AE accepted the meeting and agreed there is a real problem, a person who owns it, and a next step.
- Target: 4 meetings set for a fully ramped rep on a full week.
- Team SAO rate target: 50 percent of meetings held, judged at team level for a single week. Rep-level SAO rate is judged on a trailing four weeks, which this packet does not include.
- Riley Nguyen is in week 6 of ramp. The meetings target does not apply.
- Casey Dunn took two PTO days. The activity target does not apply.

| Rep | Dials | Conversations | Meetings set | Meetings held | SAOs |
| --- | --- | --- | --- | --- | --- |
| Jordan Hale | 140 | 22 | 5 | 4 | 2 |
| Riley Nguyen | 90 | 18 | 4 | 3 | 2 |
| Alex Brooks | 160 | 14 | 2 | 1 | 0 |
| Morgan Ibarra | 110 | 20 | 6 | 5 | 1 |
| Casey Dunn | 40 | 6 | 1 | 1 | 1 |
| Devon Park | 125 | 19 | 3 | 3 | 2 |

Prior week, team only, same definitions: meetings held 16, SAOs 9.

```text
Week: 30 Nov 2026. Illustrative activity for a fictional team.

Definitions
- Defaults in this skill, plus the user's SAO definition above.
- Voicemail is not a conversation. No-shows stay in meetings set and stay out of meetings held.

Team
- Dials 665. Conversations 99. Meetings set 21. Meetings held 17. SAOs 8.
- Connect rate 99/665 = 14.9 percent.
- Meeting set rate 21/99 = 21.2 percent.
- Hold rate 17/21 = 81.0 percent.
- SAO rate 8/17 = 47.1 percent. Denominator is large enough to show. It is still one week.

Targets, and who they cover
- Meetings set target of 4 applies to Jordan, Alex, Morgan, and Devon.
- Jordan 5, Alex 2, Morgan 6, Devon 3.
- Riley is ramping. Casey worked a partial week. Their meeting counts are reported and not scored against 4.
- Team SAO rate 47.1 percent against a 50 percent target. Near the target. Do not treat a gap of this size, on 17 meetings, as a verdict.

Reps
- Jordan Hale. Strength: 5 meetings set against a target of 4, and 2 of 4 held meetings accepted. Focus: keep the qualification bar while volume is healthy. Meeting set rate 5/22 = 22.7 percent. 1:1 question: which qualification question are you willing to teach in the Wednesday call review?
- Riley Nguyen. Strength: 4 meetings set in ramp week 6. Focus: 2 of 3 held meetings were accepted. Sample too small to judge the rate. Keep the current talk track one more week. 1:1 question: what do you want to keep from this week's conversations?
- Alex Brooks. Strength: activity is not the constraint. 160 dials, the most on the team. Focus: connect rate 14/160 = 8.8 percent, against a team rate of 14.9 percent. Meeting set rate 2/14 = 14.3 percent. SAO is 0/1. Sample too small to judge that rate. 1:1 question: on two calls that never became a conversation, what was your first sentence?
- Morgan Ibarra. Strength: 6 meetings set, the most on the team. Meeting set rate 6/20 = 30.0 percent. Focus: 1 of 5 held meetings was accepted. Sample of 5 is too small to call a rate, and it is still the coaching point. 1:1 question: on the four that were not accepted, what did the AE say was missing?
- Casey Dunn. Strength: the one held meeting was accepted. Focus: none on volume. She was out two days. Conversations 6. Sample too small to judge the rate. 1:1 question: what happened on the meeting that was accepted? Leave the dial count alone.
- Devon Park. Strength: 2 of 3 held meetings were accepted. Sample too small to judge the SAO rate. Focus: 3 meetings set against a target of 4. Connect rate 19/125 = 15.2 percent, in line with the team. 1:1 question: was the gap list coverage or the ask? Treat one short week as a question.

Prior week
- SAO rate 9/16 = 56.3 percent, then 8/17 = 47.1 percent this week. Meetings set went from an unknown prior number to 21. The user did not supply prior meetings set, so do not invent a direction for volume. Acceptance is the comparison, and it is one week.

Theme
- Morgan is creating meetings and losing them at acceptance. Alex is creating dials and losing them before a conversation. The Monday theme is the live conversation and the qualification bar.

What this review does not say
- It does not rank the six reps.
- It does not recommend HR action.
- It does not claim a rep-level SAO rate from a handful of meetings.
- It does not credit anyone with closed revenue.
```

## Related

Deal inspection for the AE book is `pipeline-hygiene`. A weak handoff that shows up as a rejected meeting can be rewritten with `bdr-ae-handoff`.
