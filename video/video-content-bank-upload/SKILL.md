---
name: video-content-bank-upload
description: "Route raw recorded videos into a content bank sheet by orientation (vertical → short form, landscape → long form), name them by topic, upload to the right raw folder, and log links and scripts for editors."
---

# Video Content Bank Upload

## When to use
Handing raw recordings to editors/publishers through a shared "content bank" spreadsheet.

## Inputs
Video files; content bank sheet with a short-form tab and a long-form tab, each linking its raw-footage folder at the top.

## Workflow
1. **Check orientation** (e.g. `ffprobe`): 9:16 vertical → short-form tab; 16:9 landscape → long-form tab.
2. **Name the file by topic.** If the filename is generic, transcribe the first ~30 seconds (speakers usually state the topic) or ask.
3. **Upload** to the raw folder linked at the top of the matching tab; get the share link.
4. **Add a row**: raw video link, script/outline/flow used, topic, date, status "Ready to edit".
5. Tell the editor and publisher what's new.

## Output
Uploaded files + new sheet rows with links.
