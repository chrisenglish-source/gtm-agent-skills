---
name: aeo-buyer-question-audit
description: "Run an answer-engine (AEO) visibility audit: build a buyer question set by capability in both category and problem language, collect answers across AI engines, and score mentioned vs cited vs recommended."
---

# AEO Buyer Question Audit

Based on [@notdwd's free AEO course](https://x.com/notdwd/status/2128961952403849361) and the open-source [OpenAEO](https://github.com/wespreadjam/openaeo) project. Written in our own words.

## When to use
You want to know whether ChatGPT, Claude, Gemini, Perplexity, Copilot and Google AI recommend your company, and for which questions.

## Inputs
- Your site URL and what you sell → `{{COMPANY}}`, `{{SITE}}`
- Starting competitor list
- (Optional) OpenAEO installed in your coding agent for automated collection

## Workflow
1. **Break the product into capabilities** (the separate jobs people pay it to do). One question group per capability.
2. **Write questions from several angles** per group: best tool for the job, a specific use case, a feature, a buyer type, a budget or constraint.
3. **Split every group into two languages**:
   - *Category language*: "best sales prospecting software for a small SaaS".
   - *Problem language*: "how do I find companies that just raised money and are hiring salespeople?"
   AI often connects you to one and not the other, and the sources differ (vendor sites dominate category answers; communities, video and reviews dominate problem answers).
4. **Review the question set by hand.** Remove questions where the buyer wouldn't pay for what you sell. Generated sets can drift into the wrong market.
5. **Freeze the set** with stable IDs so history stays comparable.
6. **Collect answers** from each engine, several runs for important questions.
7. **Score three outcomes separately**: *mentioned* (brand appears), *cited* (your page is a source), *recommended* (AI tells the buyer to choose you).
8. **Find hidden competitors**: count products that keep getting recommended; label direct, adjacent or not-an-alternative.
9. **Break results down by capability**; overall visibility can hide that a newer product line is invisible.
10. **Inspect query fan-out**: where the agent exposes its web searches, record which brands and terms it added (year, "vs", pricing) on your top 5 commercial questions.

## Output
`aeo/questions.md` (frozen set), `aeo/answers/` (raw answers with engine, date, citations), `aeo/report.md` (mentioned/cited/recommended by capability and language, competitor list, fan-out searches).

## Measurement
Run the baseline at least twice; answers vary run to run. Re-run the same questions on the same engines after changes, and track real business results (AI referrals, signups, demos, "how did you hear about us").
