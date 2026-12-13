---
name: search-console-question-mining
description: "Mine Google Search Console for the question queries your site already gets impressions for, then decide per query: improve an existing page, fix the title, or write new content."
---

# Search Console Question Mining

Based on a tip from [@Miracle_NNnn](https://x.com/Miracle_NNnn/status/2130550717593145780). Written in our own words.

## When to use
Free keyword research and content ideas from real search demand; also feeds AEO question sets.

## Workflow
1. Open Google Search Console → **Performance** → **Add filter** → **Query** → **Custom (regex)**.
2. Paste:
   ```
   ^(how|what|why|when|where|which|who|can|should|is|are|does|do)\b
   ```
3. Set a long date range (3-6 months) and sort by impressions.
4. Export the list. For each question:
   - A relevant page already exists → improve that page (avoid creating a competing page / keyword cannibalization).
   - High impressions but low CTR → rewrite the title and meta description.
   - No relevant content → add it to the content plan.
5. Add the strongest buyer-intent questions to your AEO question set.

## Output
A table: question, impressions, clicks, CTR, position, matching page (if any), action.
