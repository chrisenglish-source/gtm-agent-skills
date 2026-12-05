---
name: icp-account-research
description: "Builds a one page ICP fit and account research brief from notes the user supplies. Use when researching a target account, scoring fit, preparing outbound, or when the user mentions an account brief, firmographics, triggers, a ZoomInfo export, or who to contact first."
license: MIT
metadata:
  author: Chris English
  version: "1.0"
---

# ICP and account research brief

## Instructions

Build a one page account brief the user can trust before they write outbound or walk into a call.

Use only facts that appear in the material the user supplied. Put a source on every fact. If a fact is missing, leave it blank and list it under gaps. A blank is more useful than a plausible number.

Separate the ICP hypothesis (what the user already decided) from what the account material shows. Score the account against that hypothesis. If the hypothesis is vague, say what you would tighten, then score only the parts you can test.

Treat a ZoomInfo export, a LinkedIn page, a job post, a website, a 10-K excerpt, or a CRM note as a claim from that source. When two sources disagree, show both figures and both sources.

### Guardrails

- Do not invent headcount, revenue, a tech stack, a growth rate, or a quote.
- Do not turn a job post about one team into a claim about the whole company.
- Do not send email or update the CRM in this skill.
- If the packet cannot test a single must-have line, label the fit Unknown and ask for a better source.

## Inputs

Ask for anything here that is missing when you cannot score without it. You can still draft the brief with the gaps marked.

- Seller context. What the user sells, who it is for, and the problem it addresses. One short paragraph is enough.
- ICP hypothesis. The criteria an account must meet. Ask which lines are must-have and which are nice to have. If the user does not say, propose a split and label it as your proposal.
- Account packet. The account name plus notes, links, or pasted exports.
- Known people. Optional. Name, title, and how the user knows them.
- As of date. Optional. Use it when a figure needs a date. If the packet has no date, say the figure is undated.

## Steps

1. Restate the ICP as a checklist. Mark each line must-have or nice to have.
2. Pull facts into four groups: firmographics, how they operate, triggers, and people. Cite the source in brackets, for example `[job post]`.
3. Compare each ICP line to the facts. Mark it Met, Not met, or Unknown.
4. Assign one fit label.
   - Strong. Every must-have line is Met.
   - Partial. At least one must-have is Unknown, and none are Not met.
   - Weak. Any must-have is Not met.
   - Unknown. No must-have line can be tested.
5. List trigger events that are actually in the packet, such as a new operations leader, a relevant job post, or a new location. Leave unrelated news out.
6. Recommend one outbound angle tied to a sourced fact, and one angle to avoid, with the reason.
7. If people were supplied, name the first person to approach and why. If not, name the role to look for. Do not invent a person's name.

## Output

```text
Account:
As of:
Fit: Strong | Partial | Weak | Unknown

ICP checklist
- [Must] criterion: Met | Not met | Unknown. Evidence.

Snapshot
- Fact. [source]

Triggers
- Event. [source]

Gaps
- What is missing, and the smallest source that would fill it.

Angle
- Use:
- Avoid:

First conversation
- Person or role, and the reason.

Open questions
- ...
```

## Example

Example only. Fieldline, Ashford Facilities, and every person named in this repo's examples are fictional. Every figure is illustrative.

This brief is the start of the fictional motion. No one has been contacted yet.

Seller context. Fieldline sells job scheduling and dispatch software to multi-site service businesses. The product puts branch work into one queue.

ICP hypothesis, as given by the user.

- Must: a service business whose people visit customer sites.
- Must: 200 to 1,000 employees.
- Must: more than one branch or crew location.
- Must: United States.
- Nice: a public trace of manual scheduling.
- Nice: headquarters in Texas or a neighboring state.

Account packet, pasted by the user.

- Website locations page: "Ashford Facilities services offices, warehouses, and retail sites from 11 branches in Texas and Oklahoma."
- LinkedIn company page, undated in the paste: "481 employees." Industry shown as Facilities Services. Headquarters shown as Plano, Texas.
- Job post, "Dispatcher, Plano", dated 12 Oct 2026 in the paste: "Own the Excel schedule and after-hours callouts for the North Texas branches."
- No revenue figure, no vendor names, and no technographic export.

```text
Account: Ashford Facilities
As of: one dated item, the 12 Oct 2026 job post. Headcount is undated.
Fit: Strong

ICP checklist
- [Must] Service business with site visits: Met. Facilities service for offices, warehouses, and retail sites. [website]
- [Must] 200 to 1,000 employees: Met. 481 employees, undated. [LinkedIn company page]
- [Must] More than one location: Met. 11 branches. [website]
- [Must] United States: Met. Texas and Oklahoma. [website]
- [Nice] Public trace of manual scheduling: Met. The dispatcher post names an Excel schedule. [job post]
- [Nice] HQ in Texas or a neighbor: Met. Plano, Texas. [LinkedIn company page]

Snapshot
- Facilities services firm covering offices, warehouses, and retail sites. [website]
- 11 branches in Texas and Oklahoma. [website]
- 481 employees, undated. [LinkedIn company page]
- A Plano dispatcher role owns the Excel schedule and after-hours callouts for North Texas. [job post]

Triggers
- Hiring a dispatcher to own the Excel schedule, posted 12 Oct 2026. [job post]

Gaps
- Revenue. Not in the packet.
- Current scheduling vendor. Not named.
- Whether every branch uses the same Excel file. The job post covers North Texas only.
- Any named person. Not in the packet.

Angle
- Use: They are hiring in Plano for someone to own an Excel schedule across North Texas branches. Ask how the morning schedule is built today.
- Avoid: Do not claim the whole company has outgrown spreadsheets. The post supports North Texas only.

First conversation
- No person was supplied. Look for the leader who owns dispatch. A VP of Operations is a reasonable role to confirm later. Do not invent a name.

Open questions
- Is there a ZoomInfo export or a CRM account record to paste?
- Does Fieldline fit facilities services, or is the job model different enough that this ICP line should be tighter?
```

## Related

When names show up, continue with `buying-committee-map`. When the angle is set, draft the note with `cold-outreach-draft`.
