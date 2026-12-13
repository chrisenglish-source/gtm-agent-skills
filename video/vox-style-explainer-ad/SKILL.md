---
name: vox-style-explainer-ad
description: "Script and storyboard a Vox-style animated explainer (map/collage/annotated-diagram look, narrated, fact-driven) for a B2B ad or YouTube segment, built with AI image/video tools or drawn in code."
---

# Vox-Style Explainer Ad

Inspired by Vox-style AI ads and animations shared by [@danielfazio](https://x.com/danielfazio/status/2132072031365558751), [@faveeexd](https://x.com/faveeexd/status/2130917784435707931) and [@Bruceisrich](https://x.com/Bruceisrich/status/2130948377240064259). Their own skill kits are free downloads at their links; this is an independent, generic workflow written in our own words.

## When to use
A 30-90 second B2B ad or YouTube segment that explains a problem, a market shift or a customer story with data and visual metaphor.

## Inputs
Topic or claim, 2-5 verified facts/numbers with sources, brand colors and fonts, CTA.

## Workflow
1. **Research script** (sourced): a question hook ("Why do 70% of demos never close?"), 4-6 beats that each add one fact, and a turn where your insight/product resolves it (see `video-story-arc`). 120-200 words for 60 seconds.
2. **Visual language**: paper/collage textures, maps with animated routes, annotated charts that draw themselves, highlighted newspaper/document clippings, cut-out photos with marker circles, one accent color, condensed headline type.
3. **Storyboard** one visual per sentence: what's on screen, the motion (pan, zoom into a document, line drawing on), and the on-screen text (3-6 words max).
4. **Produce**: generate scenes with your image/video model, or draw them in code (HTML/canvas/motion library) for precise charts and maps. Keep the look consistent across scenes.
5. **Voiceover** (recorded or TTS), then align scene changes to the narration and add a light music bed and paper/whoosh effects.
6. **Check**: every number on screen matches a source; run `video-virality-check`; export 16:9 and a 9:16 cut.

## Output
Sourced script, storyboard table, scene assets, final video files.
