---
name: giky-dcc-runtime-footage-provenance
description: "Separate rendered concept material from captured gameplay in a game marketing handoff."
metadata:
  dcc-mcp:
    version: "0.1.0"
    dcc: python
    layer: domain
    tags: [production, review, domain]
---

# Gameplay footage provenance

## Inputs

Clip inventory, build IDs, captured source references and publication channels. Use only the files, previews and facts supplied for the project.

## Review

1. Label each clip gameplay, in-engine capture, or previsualization based on available evidence.
2. Keep build ID and game mode next to each captured segment.
3. Flag scene elements that a player could mistakenly infer are playable.

## Handoff

A clip provenance table with permitted captions and clips that need recapture or a clearer label.

**Acceptance check:** No concept clip is represented as primary gameplay evidence.

This workflow produces review notes and leaves the DCC scene untouched.
If a new media quote is needed, use the companion `giky-dcc-saved-quote-budget-review`
skill with an approved saved [Giky API](https://gikyapi.com/) price row.
Use the [catalog documentation](https://gikyapi.com/docs/) to confirm current
access before an operator separately approves any paid work.
