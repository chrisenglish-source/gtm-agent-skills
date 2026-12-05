# GTM Agent Skills

Ten procedures for go-to-market (GTM) work, written as agent skills.

They cover account research, outbound, discovery, Salesforce notes, pipeline review, and a weekly SDR readout. Each one is a folder with a `SKILL.md` file an agent can follow.

Use them for sales leadership, sales operations, revenue operations, and GTM roles.

## Skills

| Skill | Folder | What it produces |
| --- | --- | --- |
| ICP and account research | `icp-account-research` | A one page fit brief with sources, gaps, and a first angle |
| Buying committee map | `buying-committee-map` | Known buyers, missing roles, and a careful way to cover them |
| Cold email and LinkedIn opener | `cold-outreach-draft` | A short email and a connection note, each claim tied to a source |
| Outbound cadence | `outbound-cadence` | A multi-touch plan with a call opener, a voicemail, and stop rules |
| Discovery call prep | `discovery-call-prep` | An agenda, hypotheses, and questions for a first working call |
| Objection handling coach | `objection-handling` | A classification, a short spoken reply, and one practice turn |
| Call notes to Salesforce | `call-notes-to-crm` | Field updates a rep can apply, with blanks where the call was silent |
| BDR to AE handoff | `bdr-ae-handoff` | A brief an AE can read before the meeting |
| Pipeline hygiene | `pipeline-hygiene` | Deal risks and one manager action per deal |
| Weekly SDR review | `sdr-weekly-review` | Meetings set, SAO rate, conversion, and one coaching theme |

Worked examples are fictional. They are not a real team, a real pipeline, or a benchmark.

## How to use

The format is [Agent Skills](https://agentskills.io/specification). YAML front matter holds `name` and `description`. The rest of the file is the procedure.

Ask for the work in plain language, or name the skill. The agent drafts. You decide what gets sent, logged, or forecast.

| Tool | Project folder |
| --- | --- |
| Cursor | `.cursor/skills/<name>/` or `.agents/skills/<name>/` |
| Claude Code | `.claude/skills/<name>/` |
| Codex | `.codex/skills/<name>/` |

The same folder names in your home directory load the skill for every project. Cursor also reads the Claude Code and Codex folders. In Claude Code, `/skill-name` runs a skill directly.

Copy one skill into the tool you use:

```bash
mkdir -p .cursor/skills .claude/skills
cp -R skills/icp-account-research .cursor/skills/
cp -R skills/icp-account-research .claude/skills/
```

Copy every folder in `skills/` when you want the full set. Another agent that supports the spec can read `skills/<name>/SKILL.md` from this repo.

## Check the files

```bash
python3 scripts/validate_skills.py
```

The script checks front matter, folder names, and the required sections. The same check runs in GitHub Actions.

## About me

Chris English. Frisco, Texas. Sales leader and GTM engineer.

I started as an enterprise BDR, then managed BDR teams of up to 10 reps. Day to day that work ran through Salesforce, Gong, ZoomInfo, outbound cadences, and call scripts.

LinkedIn: https://www.linkedin.com/in/wchristopherenglish

## License

MIT. Copyright Chris English 2026. See [LICENSE](LICENSE).
