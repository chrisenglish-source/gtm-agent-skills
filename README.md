# SystemsMaxxing GTM Agent Skills

Reusable AI agent skills for B2B go-to-market: outbound, CRM and pipeline ops, answer-engine optimization (AEO), ads, social content, video and design.

A **skill** is a saved instruction file (`SKILL.md`) that tells an AI agent exactly how to do one job: when to use it, the inputs it needs, the step-by-step workflow, and what it should hand back. Prompts get you a one-off answer. Skills lock in structure, taste and brand consistency every time.

39 skills, grouped by job. Some entries are link only (SOURCE.md, no SKILL.md).

### GTM & Sales Ops (`gtm/`)

- [`account-check-in-prep`](gtm/account-check-in-prep/SKILL.md): Prep a talking track for an existing customer check-in: resolve the right account from today's calendar, read recent notes and activity, and output wins, the leak, questions and the next step.
- [`crm-call-notes-logger`](gtm/crm-call-notes-logger/SKILL.md): Find meeting notes/transcripts for recent calls, attach the full transcript to the right CRM record at the real call date, and propose follow-up tasks for approval.
- [`form-funnel-qa`](gtm/form-funnel-qa/SKILL.md): Verify that a website application/quiz form actually delivers submissions (not just shows a success screen), and that dropdown values match what the form backend accepts.
- [`funnel-automation-debugger`](gtm/funnel-automation-debugger/SKILL.md): Diagnose a broken lead-capture funnel (form → sheet → CRM → email tool → sequence) by tracing one real record through every step instead of guessing.
- [`landing-page-conversion-review`](gtm/landing-page-conversion-review/SKILL.md): Review a landing/offer page for clarity, conversion, credibility, mobile UX and integration health, then propose the smallest high-impact fixes.
- [`process-audit-optimize-automate`](gtm/process-audit-optimize-automate/SKILL.md): Consulting playbook for automating a client's workflow with AI agents: map the current state, strip waste, define inputs/tools/skills/routines, then build and test (Audit, Optimize, Automate).
- [`renewal-window-roster`](gtm/renewal-window-roster/SKILL.md): List current customers whose contract/program ends in the next N weeks so the team can work renewals before they lapse.
- [`sales-call-prep-nepq`](gtm/sales-call-prep-nepq/SKILL.md): Prep a sales or account call: pull recent activity and CRM history, then write a one-page briefing plus an NEPQ-style question track (situation, problem, consequence, solution awareness, commitment).
- [`signal-based-lead-finder`](gtm/signal-based-lead-finder/SKILL.md): Find in-market prospects on X/LinkedIn who are publicly describing the problem you solve, score them, and draft helpful (non-salesy) replies for human review.
- [`signal-based-linkedin-outreach`](gtm/signal-based-linkedin-outreach/SKILL.md): Run LinkedIn outreach to buyers who are already active in your market (engaging with competitors, influencers, or posting that they need help), with human-written first messages that lead with something useful.
- [`win-back-roster`](gtm/win-back-roster/SKILL.md): Pick former customers worth a win-back check-in and draft unsent, non-pitchy emails from their CRM history.
- [`cold-email-outbound`](gtm/cold-email-outbound/SKILL.md): Plan and draft a B2B cold email sequence (opener plus day 3 and day 7 follow-ups) with deliverability, list hygiene and compliance checks. Drafts only.
- [`crawl4ai`](gtm/crawl4ai/SOURCE.md) (link only): Open-source crawler for turning public company sites and directories into text for lead research.
- [`firecrawl`](gtm/firecrawl/SOURCE.md) (link only): Scraping and extraction API, with ISC-licensed lead-gen skills in firecrawl/skills. Needs paid API keys.
- [`n8n-cold-email`](gtm/n8n-cold-email/SOURCE.md) (link only): n8n workflow automation and its cold-email writing skill, linked because of its license.

### AEO (Answer Engine Optimization) & Search (`aeo/`)

- [`aeo-buyer-question-audit`](aeo/aeo-buyer-question-audit/SKILL.md): Run an answer-engine (AEO) visibility audit: build a buyer question set by capability in both category and problem language, collect answers across AI engines, and score mentioned vs cited vs recommended.
- [`aeo-citation-outreach`](aeo/aeo-citation-outreach/SKILL.md): Build an outreach list from the third-party pages AI engines actually cite for your buying questions, prioritized by citation count and whether they mention you.
- [`aeo-fact-check`](aeo/aeo-fact-check/SKILL.md): Extract every factual claim AI engines make about your product, compare to your live site, trace errors to their source, and check that crawlers can read your key pages.
- [`aeo-lost-answer-diagnosis`](aeo/aeo-lost-answer-diagnosis/SKILL.md): For each high-value AI answer where a competitor won, diagnose why (from the cited pages and fan-out searches) and turn it into an evidence-backed fix or content brief.
- [`search-console-question-mining`](aeo/search-console-question-mining/SKILL.md): Mine Google Search Console for the question queries your site already gets impressions for, then decide per query: improve an existing page, fix the title, or write new content.

### Ads (`ads/`)

- [`linkedin-ads-performance`](ads/linkedin-ads-performance/SKILL.md): Report how LinkedIn ads are really doing: named campaign spend vs real (non-test) lead-gen form fills vs leads in the CRM, and whether the ad or the CRM handoff is the break.
- [`static-ad-builder`](ads/static-ad-builder/SKILL.md): Build static (image) ads that scale: swipe from adjacent brands, break winners down mechanically, keep it simple, use proven structures, and ship every static as a congruent 'ad unit'.

### Social Content (`content/`)

- [`batch-icp-posts`](content/batch-icp-posts/SKILL.md): Draft a requested number of ICP posts for X, LinkedIn and Threads that each install a buying belief and move the right buyer toward your offer.
- [`batch-lead-magnet-posts`](content/batch-lead-magnet-posts/SKILL.md): Draft lead-magnet posts with platform-native CTAs (comment/DM keyword or link) that turn engagement into conversations and email signups.
- [`batch-single-posts`](content/batch-single-posts/SKILL.md): Draft single-post 'bangers' (not threads) using proven single-tweet patterns, with an optional newsletter or offer CTA.
- [`listicle-mini-threads`](content/listicle-mini-threads/SKILL.md): Write high-volume Threads/X mini-threads (7-8 posts) in a practical listicle format: curiosity hook + item 1, one item per post, practical close.
- [`research-backed-posts`](content/research-backed-posts/SKILL.md): Verify a cited study and turn it into an accurate, evidence-led social post, or reject it if the claim can't be supported.
- [`social-calendar-audit`](content/social-calendar-audit/SKILL.md): Audit a scheduled social calendar (Typefully, Buffer, etc.): back up, classify by platform/CTA/media, fix spacing and CTA issues, re-verify, and report exact counts.
- [`testimonial-posts`](content/testimonial-posts/SKILL.md): Turn verified customer results into social-proof posts with an evidence ledger, never inventing or padding claims.
- [`viral-thread-repurpose`](content/viral-thread-repurpose/SKILL.md): Adapt a proven viral post or thread (yours or another creator's) into an original draft that keeps the winning structure, fixes weak claims, and flags any reused visuals for review.

### Video (`video/`)

- [`reverse-engineer-video-style`](video/reverse-engineer-video-style/SKILL.md): Break down any reference video shot by shot (filmed, AI-generated or coded) with the open-source rea-video tool, then remake its edit style with your own brand colors, fonts and footage.
- [`short-form-video-pipeline`](video/short-form-video-pipeline/SKILL.md): Approval-gated pipeline for talking-head short-form (9:16 split-screen) and long-form (16:9) videos: topic → script → record → edit → private review → publish and log.
- [`testimonial-editor-brief`](video/testimonial-editor-brief/SKILL.md): Turn a customer interview transcript into a practical editor brief: ranked exact-quote hooks, cold open, body sequence, on-screen result overlays and CTA, with no invented claims.
- [`testimonial-thumbnail-prompt`](video/testimonial-thumbnail-prompt/SKILL.md): Write a production-ready image-generation prompt for a 16:9 testimonial/case-study thumbnail from a reference layout and a real photo of the customer.
- [`video-content-bank-upload`](video/video-content-bank-upload/SKILL.md): Route raw recorded videos into a content bank sheet by orientation (vertical → short form, landscape → long form), name them by topic, upload to the right raw folder, and log links and scripts for editors.
- [`video-story-arc`](video/video-story-arc/SKILL.md): Structure any video (short, launch, ad, YouTube) on a 5-beat arc (Before, Break, Climb, Turn, Land) with the customer as hero and the product arriving at the turn.
- [`video-virality-check`](video/video-virality-check/SKILL.md): Score a video script, cut or idea against a 7-question virality flowchart (known format, broken expectation, product out of the hook, about the viewer, new every frame, one-sentence retell, share makes them look good) and fix the first failing step.
- [`viral-format-research`](video/viral-format-research/SKILL.md): Find and reverse-engineer proven short-form formats: search what your audience is into, save breakout videos from small accounts, log them second by second, and remake the structure with your brand.
- [`vox-style-explainer-ad`](video/vox-style-explainer-ad/SKILL.md): Script and storyboard a Vox-style animated explainer (map/collage/annotated-diagram look, narrated, fact-driven) for a B2B ad or YouTube segment, built with AI image/video tools or drawn in code.
- [`youtube-case-study-packaging`](video/youtube-case-study-packaging/SKILL.md): Package long-form customer stories for YouTube one at a time: identify the right asset, lock title/description/thumbnail to verified facts, schedule, then cut Shorts from the long-form.

### Design (`design/`)

- [`flyer-carousel`](design/flyer-carousel/SKILL.md): Design social carousels, single flyers and YouTube thumbnails from a brief plus inspiration images: agree a look, storyboard as one HTML file, get approval, then export PNGs.
- [`unvibe`](design/unvibe/SKILL.md): Design or audit a website/landing page so it doesn't look AI-generated: define quality first, pick a look from the subject, follow 11 house rules (no eyebrow labels, no gradients, real contrast numbers, etc.) and a finish checklist.

## How to install and use

Each skill is a folder with a `SKILL.md` file (YAML frontmatter with `name` and `description`, then the instructions).

**Claude Code**
```bash
git clone https://github.com/chrisenglish-source/gtm-agent-skills
mkdir -p ~/.claude/skills
cp -r gtm-agent-skills/*/* ~/.claude/skills/
```
Claude picks a skill automatically when your request matches its description, or call it by name (e.g. "use the static-ad-builder skill").

**Cursor / Codex / other coding agents**: copy the skill folders into your project (e.g. `.cursor/skills/` or `skills/`) and reference them from your rules file (`AGENTS.md`, `.cursor/rules`, `CLAUDE.md`).

**OpenClaw and similar agent runtimes**: drop the folders into the agent's `skills/` directory in its workspace and restart or reload skills.

**ChatGPT, Claude.ai, Gemini (chat apps)**: paste the `SKILL.md` content as your first message, or add it to a Project / custom GPT / Gem's instructions.

### Make them yours
Skills use placeholders like `{{ICP}}`, `{{OFFER_URL}}`, `{{CRM}}`, `{{BRAND_DARK_COLOR}}`. Replace them with your own details, or tell the agent your values in the chat. Add your own voice guide, buying beliefs and CTA rules: the more specific, the better the output.

### Ground rules baked into these skills
- Humans approve anything that goes out the door (posts, emails, DMs, payments).
- Never invent numbers, testimonials or results. Unknowns are marked TBD.
- Read-only first: diagnose before changing live systems.

## Credits

Several skills are written in our own words from public workflows shared by these creators. Go follow them and grab their originals:

- [@notdwd](https://x.com/notdwd/status/2128961952403849361): free AEO course; open-source [OpenAEO](https://github.com/wespreadjam/openaeo) (aeo-buyer-question-audit, aeo-lost-answer-diagnosis, aeo-citation-outreach, aeo-fact-check)
- [@Miracle_NNnn](https://x.com/Miracle_NNnn/status/2130550717593145780): Search Console question filter (search-console-question-mining)
- [@JJasperClark](https://x.com/JJasperClark/status/2129078121265828324): winning static ads (static-ad-builder)
- Koladele Olaitan, [@publikphigor](https://x.com/publikphigor/status/2131420187429654548): Unvibe and Flyer Carousel prompts; full originals free at [publikphigor.com/gift](https://publikphigor.com/gift) (unvibe, flyer-carousel)
- [@tuanle](https://x.com/tuanle/status/2131856646502748251): virality flowchart, [storytelling masterclass](https://x.com/tuanle/status/2131047760195670502), [format research](https://x.com/tuanle/status/2117796688278532144) (video-virality-check, video-story-arc, viral-format-research)
- [@coreyganim](https://x.com/coreyganim/status/2131859773368959456): AOA client playbook (process-audit-optimize-automate) and the [rea-video tip](https://x.com/coreyganim/status/2131017622896439571); [rea-video](https://github.com/JuneYaooo/rea-video) by JuneYaooo (reverse-engineer-video-style)
- [@Aidanb2b](https://x.com/Aidanb2b/status/2131841521825743273): signal-based LinkedIn outreach (signal-based-linkedin-outreach)
- Vox-style inspiration: [@danielfazio](https://x.com/danielfazio/status/2132072031365558751), [@faveeexd](https://x.com/faveeexd/status/2130917784435707931), [@Bruceisrich](https://x.com/Bruceisrich/status/2130948377240064259) (vox-style-explainer-ad)

### More free skill kits worth grabbing (from their creators)
These creators share their own downloadable video skills. Get them directly from their posts:
- Vox-style map and case-file animation kits: [@faveeexd](https://x.com/faveeexd/status/2130917784435707931), [@Bruceisrich](https://x.com/Bruceisrich/status/2130948377240064259)
- 2D animated history Shorts: [@theoardley](https://x.com/theoardley/status/2130774123584372888)
- 3D explainer story reels: [@innopro_](https://x.com/innopro_/status/2131537021906604100)
- Cinematic AI edits: [@maubaron](https://x.com/maubaron/status/2131764188125016100)

All other skills are original SystemsMaxxing workflows. Third-party names and trademarks belong to their owners.

---
Built by **SystemsMaxxing**. Want new skills as they ship? Join the email list linked in the video description.
