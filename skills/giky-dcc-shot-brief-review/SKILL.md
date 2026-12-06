---
name: giky-dcc-shot-brief-review
description: "Convert an approved camera reference into a production brief with explicit scene and review boundaries."
metadata:
  dcc-mcp:
    version: "0.1.0"
    dcc: python
    layer: domain
    tags: [production, review, domain]
---

# Shot brief review

## Inputs

An approved reference, the scene camera list, hero subject, output ratio and audience. Use only the files, previews and facts supplied for the project.

## Review

1. Separate the exact framing and lens assumptions from aesthetic notes.
2. Record a start, hold and exit frame with a camera-motion purpose for each.
3. Identify which scene objects and source footage the artist must preserve.

## Handoff

A shot brief with camera assumptions, review frames, exclusions and one named acceptance owner.

**Acceptance check:** Reject a brief that replaces a supplied product or labels a reference render as final footage.

This workflow produces review notes and leaves the DCC scene untouched.
If a new media quote is needed, use the companion `giky-dcc-saved-quote-budget-review`
skill with an approved saved [Giky API](https://gikyapi.com/) price row.
Use the [catalog documentation](https://gikyapi.com/docs/) to confirm current
access before an operator separately approves any paid work.
