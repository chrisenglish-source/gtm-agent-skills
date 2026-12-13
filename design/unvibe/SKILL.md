---
name: unvibe
description: "Design or audit a website/landing page so it doesn't look AI-generated: define quality first, pick a look from the subject, follow 11 house rules (no eyebrow labels, no gradients, real contrast numbers, etc.) and a finish checklist."
---

# Unvibe (anti-AI-slop web design)

Summarized from the free **Unvibe** prompt by Koladele Olaitan ([@publikphigor](https://x.com/publikphigor/status/2131420187429654548)). Get the full original at **[publikphigor.com/gift](https://publikphigor.com/gift)**. This is our own summary, not the original prompt.

## When to use
- **Build mode**: "Build a landing page for {{BUSINESS}}."
- **Audit mode**: "Audit this page and fix what looks AI-made" (paste code or a screenshot).

Order of authority: the person's brief > house rules > design principles > defaults. An explicit request ("use a gradient here") overrides a rule for that spot only.

## Before designing
1. Write **one line that defines quality** for this project and use it to settle trade-offs.
2. List what the site must do and who visits; give every section one job.
3. Choose fonts, colors, density, radius, grid and motion **from the subject**, not habit.

## House rules (short version)
1. No pill rows joined by middots; put metadata in a sentence, caption or table.
2. No small uppercase "eyebrow" labels above headings.
3. One creative highlight idea tied to the brand (not just bold or a yellow marker), used sparingly.
4. No thick colored side borders on cards, quotes or alerts.
5. Fewer lines; separate with space and type. Lines only where they do a job (tables, forms).
6. Fonts with character; avoid the default sans/serif crowd (Inter, Roboto, Poppins, Montserrat, DM Sans, Space Grotesk, Playfair, Fraunces and similar). Say why you chose each face.
7. Palettes that pass WCAG 2.2 AA, **calculated, not eyeballed** (4.5:1 body, 3:1 large text and UI).
8. No gradients or glowing blobs; flat color, photography, texture and type.
9. Quiet motion: short, small, opacity/transform only; none with reduced-motion on.
10. No decorative 01/02/03 numbering (real sequences may keep numbers).
11. One accent color, used for the one action that matters.

## Other tells to remove
Template layout (centered hero, two buttons, fake logo row, three emoji icon cards, testimonial carousel, "Most popular" badge); emoji as icons; glassmorphism and big soft shadows; purple-to-blue anything; default dark mode with neon; hype copy ("unlock", "empower", "seamless", "elevate"), three-word slogans and self-praise.

## Audit output format
For each problem: **where → which rule → what to change**, then apply the fixes.

## Finish checklist
44×44px tap targets; no sideways scroll at 390px; no layout shift while loading; hover, pressed and visible focus states on every control; forms keep input and show errors beside the field; 404 and footer get the same care as the hero; real links (no "#").
