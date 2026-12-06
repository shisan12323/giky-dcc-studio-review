---
name: giky-dcc-character-silhouette-review
description: "Identify readability and pose issues in approved character turntable samples."
metadata:
  dcc-mcp:
    version: "0.1.0"
    dcc: python
    layer: domain
    tags: [production, review, domain]
---

# Character silhouette review

## Inputs

Front, three-quarter and profile preview frames plus the silhouette cues the artist intends to preserve. Use only the files, previews and facts supplied for the project.

## Review

1. Check the outline at thumbnail size, including hand-to-torso gaps and accessory overlap.
2. Record camera angle and frame for each failing cue.
3. Separate pose fixes from lighting-only improvements.

## Handoff

A pose and camera review sheet with frame references and mandatory silhouette features.

**Acceptance check:** Every mandatory feature can be verified in at least two planned views.

This workflow produces review notes and leaves the DCC scene untouched.
If a new media quote is needed, use the companion `giky-dcc-saved-quote-budget-review`
skill with an approved saved [Giky API](https://gikyapi.com/) price row.
Use the [catalog documentation](https://gikyapi.com/docs/) to confirm current
access before an operator separately approves any paid work.
