---
name: form-funnel-qa
description: "Verify that a website application/quiz form actually delivers submissions (not just shows a success screen), and that dropdown values match what the form backend accepts."
---

# Form Funnel QA

## When to use
A form "works" in the UI but no row/lead appears; or you're changing form options or quiz copy.

## Workflow
1. **Treat the on-page success state as UI only.** Many embeds post with no-cors and advance regardless of the result.
2. **Read the live form definition** (e.g. Google Forms' public load data) and list the exact accepted choice labels for each dropdown. Ship only labels that exist; map anything else through "Other" in your submit code, on every page that shares the form.
3. **Send a real test POST** to the form's submit endpoint with clearly labeled test data ("Funnel QA, do not call"). Expect success (e.g. HTTP 200 with a confirmation message); a 400 means a rejected choice or a missing required field.
4. **Confirm the downstream row/lead exists**, then delete or tag the test.
5. For quiz funnels: verify the live HTML (not just source), hide internal scores if they shouldn't be shown, and make sure the result page asks for one clear action.

## Output
Pass/fail per form with evidence (status code, row link) and any mapping fixes.
