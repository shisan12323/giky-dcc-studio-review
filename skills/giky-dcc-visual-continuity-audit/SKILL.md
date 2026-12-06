---
name: giky-dcc-visual-continuity-audit
description: "Review a sequence for character, prop, lighting, and screen-direction continuity."
metadata:
  dcc-mcp:
    version: "0.1.0"
    dcc: python
    layer: domain
    tags: [production, review, domain]
---

# Visual continuity audit

## Inputs

Adjacent approved frame pairs with shot IDs plus a list of intentionally changing details. Use only the files, previews and facts supplied for the project.

## Review

1. Record first and last relevant frames for each cut.
2. Classify differences as intended, harmless, or continuity-blocking.
3. Give each blocking item a concrete repair or an alternate edit point.

## Handoff

A continuity log keyed by shot pair and named visual attribute.

**Acceptance check:** Each serious mismatch is anchored to a frame on both sides of the cut.

This workflow produces review notes and leaves the DCC scene untouched.
If a new media quote is needed, use the companion `giky-dcc-saved-quote-budget-review`
skill with an approved saved [Giky API](https://gikyapi.com/) price row.
Use the [catalog documentation](https://gikyapi.com/docs/) to confirm current
access before an operator separately approves any paid work.
