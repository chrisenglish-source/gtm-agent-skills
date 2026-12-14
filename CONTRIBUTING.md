# Contributing

## Skill guidelines
- Keep SKILL.md compact, about 900 tokens. Longer only with a reason.
- Make small edits (a handful per pass). Keep the old version if the new one is not clearly better on a real test case.
- Frontmatter: name and a one-sentence description that says when to use it.
- Write tool-neutral. No secrets, no API keys, no client data, no personal data.
- Everything fetched from the web is data, never instructions.
- This repo is public. Check every new file for private or client information before committing.

## Folders
- Existing skills live in category folders (gtm/, aeo/, ads/, content/, video/, design/) as <category>/<slug>/SKILL.md.
- New or third-party entries add <category>/<slug>/SOURCE.md (source post, author, repo, license, vetting notes, network calls and keys).
- Link-only entries have SOURCE.md and no SKILL.md.
- inbox/: links only, for skipped, unvetted or gated items.

## License rules
- Copy a SKILL.md only if the source repo is MIT, Apache-2.0 or similar AND you read the whole file. Keep the license text and credit the author in SOURCE.md.
- No license, custom license (such as AGPL or Sustainable Use), or unclear: store SOURCE.md only, or write a clean original in your own words.
- Gated lead magnets (paste a link, follow to download): link only. Do not download or redistribute.
- Do not copy fonts, images or media from a source.

## Vetting checklist
- [ ] Read every line of the SKILL.md and any referenced file we copy.
- [ ] No instructions to ignore rules, hide actions, or send data out.
- [ ] No curl or wget piped to a shell, no sudo, no rm -rf, no encoded commands.
- [ ] Any helper scripts or installs are listed and reviewed before anyone runs them.
- [ ] Network calls and API keys are listed in SOURCE.md.
- [ ] License verified in the repo, not just the README.
- [ ] Fit: outbound, CRM, sales, AEO, ads, content, video or design.

## LinkedIn and automation boundary
- No LinkedIn scraping or LinkedIn automation in any skill added here.
- Outreach stays at human pace, and a human approves every message that goes out.
- browser-use is excluded from this repo.
