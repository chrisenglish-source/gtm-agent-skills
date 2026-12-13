---
name: testimonial-thumbnail-prompt
description: "Write a production-ready image-generation prompt for a 16:9 testimonial/case-study thumbnail from a reference layout and a real photo of the customer."
---

# Testimonial Thumbnail Prompt

## When to use
Packaging a customer story video for YouTube.

## Inputs
- Reference thumbnail (your established layout)
- A good-quality photo of the customer (e.g. their professional headshot), never a frame grabbed from the video
- Role, company, result (e.g. "3X PIPELINE"), timeframe

## Prompt template
"Create a 16:9 (1280×720) premium case-study thumbnail matching the supplied reference layout. Use the supplied photos for the people and preserve their identity, clothing and expression: customer on the left, host on the right, cropped mid-torso up, angled toward center, faces large. Background: {{BRAND_DARK_COLOR}} studio backdrop with subtle texture; thin accent bands only at the far edges. Centered stack between them: a thin outlined box with role (line 1) and company (line 2); a thin accent rule; one huge result stat '{{RESULT}}' in a tall, bold, condensed all-caps face; a smaller line 'IN {{TIMEFRAME}}'. Clean, high contrast, editorial, credibility-first. No extra text, logos or emoji."

## Checks
Readable at phone size; numbers match the verified case study; consent to use the customer's likeness.
