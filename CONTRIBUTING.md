# Contributing

Improvements are welcome. Keep each change small and specific.

## Add or edit a skill

1. Put the skill in `skills/<name>/SKILL.md`.
2. `<name>` uses lowercase letters, numbers, and single hyphens. It matches the `name` field in the front matter.
3. `description` is one line. It says what the skill does and when to use it, including the words `Use when`.
4. The body has these sections: `Instructions`, `Inputs`, `Steps`, `Output`, and `Example`.
5. Examples use fictional companies and people. Every figure is labeled illustrative.
6. Leave out confidential material from any employer. That includes customer lists, pricing, internal talk tracks, and pipeline numbers from a real book of business.

## Check

From the repo root:

```bash
python3 scripts/validate_skills.py
```

Open a pull request that says what changed and why.
