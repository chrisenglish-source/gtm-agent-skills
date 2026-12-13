---
name: crm-call-notes-logger
description: "Find meeting notes/transcripts for recent calls, attach the full transcript to the right CRM record at the real call date, and propose follow-up tasks for approval."
---

# CRM Call Notes Logger

## When to use
After prospect/customer calls, to get word-for-word transcripts and next steps into your CRM (Close, HubSpot, Salesforce, etc.). Also answers "do we have notes for the call with X?"

## Inputs
- Notes source (Google Meet/Gemini notes, Zoom, Fathom, voice memos)
- CRM API access → `{{CRM}}`
- Look-back window (default 7 days)

## Workflow
1. **Find notes.** Search the notes source for the window. Exclude files already processed (keep a processed list).
2. **Skip internal meetings.** Only log calls with prospects or customers.
3. **Resolve exactly one CRM record** per call: search by attendee email first, then name and nicknames. If two records could match, stop and ask.
4. **Set the activity date to the real call time**, not "now". If your automation tool can't set a historical date, use the CRM's API directly.
5. **Voice memos**: transcribe locally (e.g. faster-whisper), note audio quality limits, never invent the other person's lines.
6. **Write the note**: context, numbers and goals stated, blockers, offer discussed, next steps with owners, then the **full transcript verbatim** (or attach it as a .txt).
7. **Propose follow-up tasks** and show them for approval before creating them.
8. **"Do notes exist?" checks**: re-check live (CRM, notes drive, calendar attachments). Missing auto-notes doesn't mean no notes; only report "none" after all three are empty.

## Output
CRM note per call with transcript, a processed-files log, and a list of proposed tasks.

## Guardrails
Never email the contact. Never summarize away the transcript when the transcript is requested.
