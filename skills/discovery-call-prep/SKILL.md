---
name: discovery-call-prep
description: "Prepares a first working call with an agenda, hypotheses to test, and questions tied to useful answers. Use when the user has a discovery call, a qualification call, or a first meeting and wants a plan before they join."
license: MIT
metadata:
  author: Chris English
  version: "1.0"
---

# Discovery call prep

## Instructions

Prepare the call the user is about to have. A BDR qualification call and an AE discovery call are different lengths and different jobs. Ask which one this is. If they do not say, assume a 25 minute qualification call whose job is to confirm a real workflow problem, the people in it, and whether a next meeting is earned.

The prep doc is a set of hypotheses to test. It is not a script to read and it is not a demo plan.

### Guardrails

- Mark each hypothesis as sourced or untested. Ask an untested hypothesis as a question.
- Do not write a dollar impact the buyer has not stated.
- Do not plan a product tour in the first half of a qualification call.
- Do not treat "they took the meeting" as qualification.
- If the user says an AE is running a 45 minute discovery, widen the agenda and mark which questions the BDR should leave alone.

## Inputs

- Meeting type, length, date, and who will be in the room.
- Account research and any prior notes, with sources.
- What the user sells, in one paragraph.
- Qualification bar, if the team has one. For example: a problem in the buyer's words, a person who owns it, and a next step with the right people.
- Topics the user already promised to cover, or promised not to cover.

## Steps

1. Write the job of this call in one sentence.
2. List hypotheses. For each one, cite the source or write "untested".
3. Build a timed agenda that leaves the last few minutes for a next step or a clean stop.
4. Write five to eight questions. For each question, say what a useful answer includes and when to stop pushing.
5. List landmines: leading questions, early pricing, invented ROI, and booking the next meeting before the problem has been described.
6. Write the opening in three or four sentences. Confirm the time box and the purpose. Do not open with a monologue about the seller.

## Output

```text
Meeting:
Job of the call:

Hypotheses
- H1. Sourced | Untested. How you will test it.

Agenda
- Minute range. What happens.

Questions
1. Question. A useful answer includes... Stop pushing if...

Opening
...

Landmines
- ...

Qualified enough for a next meeting when
- ...
```

## Example

Example only. The companies and people are fictional. Every figure is illustrative.

Prep for 24 Nov 2026. The call is 25 Nov 2026. Maya replied to the first note and agreed to talk. Luis has not been on a call.

Inputs used.

- 25 minutes. Jordan Hale with Maya Chen, VP of Operations, Ashford Facilities.
- Website: 11 branches in Texas and Oklahoma.
- Job post, 12 Oct 2026: Plano dispatcher owns the Excel schedule for North Texas.
- Leadership page: Luis Ortega, Director of Dispatch. Helen Cho, CFO. Andre Walsh, IT Manager.
- Team bar, supplied by the user: the buyer describes a real problem, names someone who lives with it, and agrees to a next step with that person. A meeting on the calendar is not, by itself, a sales accepted opportunity.

```text
Meeting: 25 Nov 2026, 25 minutes, Jordan Hale and Maya Chen
Job of the call: learn how one North Texas branch builds the day, and decide if a working session with the person who owns that file is earned.

Hypotheses
- H1. North Texas scheduling involves an Excel file. Sourced: job post, 12 Oct 2026. Test by asking her to walk through yesterday morning at one branch.
- H2. All 11 branches use the same file. Untested. The locations page proves 11 branches. It does not prove one process. Ask what she has seen outside North Texas.
- H3. Maya owns the budget. Untested. Title only. Ask who else would have to agree before they looked at software. Do not call her the economic buyer on the call.
- H4. Luis Ortega is the daily owner. Untested. Title is Director of Dispatch. Ask who owns the file.

Agenda
- 0 to 2. Purpose and time box. If she does not own this topic, ask who does and stop.
- 2 to 10. Yesterday morning at one branch.
- 10 to 15. A real case of the day going wrong.
- 15 to 20. Who else was in that case.
- 20 to 23. What they have already tried.
- 23 to 25. Next step, or a clean close.

Questions
1. Walk me through how yesterday's schedule was built for one North Texas branch. A useful answer names the person, the file, the time of day, and what happens when a tech calls out. Stop pushing if she says she does not see that level. Ask who does.
2. Tell me about the last time two techs were put on the same job. A useful answer is a recent example, who fixed it, and how long it took. If she has no example, do not offer one.
3. Which branches does that story cover? A useful answer separates what she has seen from what she assumes.
4. Who else feels that when it happens? A useful answer is a name and a title, or a clear "I have not asked them."
5. What have you already tried to change? A useful answer is a past attempt, including one that failed.
6. If this is worth a closer look, who else needs to be in the room? A useful answer is a person and what they would need to see.

Opening
Maya, I have 25 minutes and I want to keep them. I saw the Plano post about owning the Excel schedule, and I want to understand how a branch actually builds the day. If this is not your problem, tell me whose it is and I will get out of your way.

Landmines
- Do not open with a demo.
- Do not ask, "Since all 11 branches use Excel..." They may not.
- Do not turn a story into a cost figure.
- Do not tell her the team has outgrown Excel.
- Do not book the AE until she has described a problem in her own words and named someone who should attend.

Qualified enough for a next meeting when
- She describes the workflow from her own week.
- She names a person who touches it.
- She agrees that person should be in a follow-up.
- Price, contract, and a close date can all still be unknown. Write them as not established.
```

## Related

After the call, log it with `call-notes-to-crm`. If she pushes back, use `objection-handling` before you write the next step.
