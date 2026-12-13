---
name: aeo-fact-check
description: "Extract every factual claim AI engines make about your product, compare to your live site, trace errors to their source, and check that crawlers can read your key pages."
---

# AEO Fact Check

Based on [@notdwd's free AEO course](https://x.com/notdwd/status/2128961952403849361) and the open-source [OpenAEO](https://github.com/wespreadjam/openaeo) project. Written in our own words.

## When to use
Before writing more content; outdated facts on your own site often cost recommendations.

## Workflow
1. From all collected answers (including unbranded ones) extract claims about your product: pricing, plans, limits, features, integrations, who it's for.
2. Compare each claim to your live website and docs.
3. For every wrong claim, find the cited source. Often it's your own old guide, changelog or pricing page; sometimes an outdated third-party review.
4. Fix or redirect your stale pages; request corrections from third parties.
5. **Crawlability check** on important pages: noindex or blocked AI crawlers, outdated URLs still being cited, pricing rendered only by JavaScript, different robots rules on docs vs main site.

## Output
Claims table (claim, engine, correct?, source, fix) + crawlability issues list.
