---
name: process-audit-optimize-automate
description: "Consulting playbook for automating a client's workflow with AI agents: map the current state, strip waste, define inputs/tools/skills/routines, then build and test (Audit, Optimize, Automate)."
---

# Process Audit → Optimize → Automate (AOA)

Based on the 4-page AOA playbook shared by [@coreyganim](https://x.com/coreyganim/status/2131859773368959456). Written in our own words.

## When to use
Before building any AI agent or automation for a client or internal team. Rule: never throw AI at a broken process.

## Step 1: Map the current state
- Get the person who actually does the work on a call. Have them run the process live on screen share and record it.
- Ask: What kicks this off? Why do you do this step? Would we do it regardless? Where are you waiting on someone else? How long does this take per day?
- Label every step: **value-adding**, **required control** (a check you can't skip), or **avoidable work** (copy-paste, re-entry, repeat lookups).
- Metrics panel: hands-on time, wait time, volume. Anything unknown is "TBD". Never invent a number.

## Step 2: Map the future state (strip waste first)
- Delete steps that exist "because we've always done it."
- Only then add AI: the agent does the busywork (gathering evidence, drafting, monitoring); a human approves anything that goes out the door.
- Gate: the budget owner approves the future-state map before anything is built (a short screen recording walking through both maps works well).

## Step 3: Color in the future state, box by box
- **Required inputs**: data for the knowledge base.
- **Tools to connect**: the connectors the agent needs.
- **Skills**: checklists for how each task is done (SKILL.md files like the ones in this repo).
- **Routines**: work that runs on a schedule or when something happens.

## Step 4: Build
- Create the skills and routines, add connectors.
- Test against 3 real cases from the client's history before go-live.

## Output
Current-state map, future-state map, approval, build checklist, test results.

## Notes
Mapping alone is often a paid deliverable; the automation can be a separate project. Expect about 80% of the work to be questions and process understanding.
