---
name: short-form-video-pipeline
description: "Approval-gated pipeline for talking-head short-form (9:16 split-screen) and long-form (16:9) videos: topic → script → record → edit → private review → publish and log."
---

# Short-Form Video Pipeline

## Formats
- Short form: 9:16 stacked split-screen (visual on top, speaker underneath the whole time).
- Long form: 16:9.

## Flow
1. Topic proposed → owner approves.
2. Script drafted (tie it to a real recent customer conversation when possible) → owner approves. For the owner's own recordings, a loose beat framework often beats a word-for-word script.
3. Record. What's said on camera overrides the script.
4. Edit; export captioned and no-caption versions.
5. Private share link → owner approves.
6. Upload finals to the private finals folder and log each one (date, topic, link, platform) for the weekly report.

## Rules
- File names: `YYYY-MM-DD_topic_vN_(captions|nocap).mp4`.
- Every video ends with one consistent CTA (e.g. "If that's you, DM me {{KEYWORD}}"; on YouTube use "link in the description").
- No invented stats or testimonials; consent for any customer clip.
- Run `video-virality-check` on the script before recording.
