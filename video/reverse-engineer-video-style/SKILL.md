---
name: reverse-engineer-video-style
description: "Break down any reference video shot by shot (filmed, AI-generated or coded) with the open-source rea-video tool, then remake its edit style with your own brand colors, fonts and footage."
---

# Reverse-Engineer a Video Style

Based on [@coreyganim's post](https://x.com/coreyganim/status/2131017622896439571) about the open-source [rea-video](https://github.com/JuneYaooo/rea-video) project. Written in our own words.

## When to use
You like the editing style of a video (an intro, an ad, a format) and want your own version with your brand.

## Requirements
A coding agent that can run commands (Claude Code, Codex, Cursor), Python 3.10+, ffmpeg.

## Workflow
1. Ask your agent: "Install https://github.com/JuneYaooo/rea-video, then break down this video: /path/to/reference.mp4". It outputs a shot-by-shot breakdown (VIDEO.md format): which shots are filmed, AI-generated or coded, timings, transitions, text, motion.
2. Review the breakdown and mark the elements you want: pacing, transitions, type animation, layouts.
3. Have the agent rebuild those elements in code (e.g. an HTML/motion or video-editing pipeline) using **your** brand colors, fonts, logo and footage.
4. Render a draft, compare side by side with the reference for pacing, then adjust.
5. Don't reuse the reference's footage, music or characters; copy the structure, not the content.

## Output
Breakdown file, your brand-adapted edit, and notes on what was changed.
