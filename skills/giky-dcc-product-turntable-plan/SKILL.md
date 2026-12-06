---
name: giky-dcc-product-turntable-plan
description: "Plan a reproducible turntable sequence for product review, with timing and coverage criteria."
metadata:
  dcc-mcp:
    version: "0.1.0"
    dcc: python
    layer: domain
    tags: [production, review, domain]
---

# Product turntable plan

## Inputs

Product dimensions, intended rotation period, frame rate, material and approved angle references. Use only the files, previews and facts supplied for the project.

## Review

1. Decide whether the camera or product rotates and record that decision.
2. Choose views that show construction, labeling and material without hiding important details.
3. Include seam frames and a hold window to inspect animation discontinuities.

## Handoff

Frame ranges and turntable checkpoints for visual review before final rendering.

**Acceptance check:** The start and end can be compared and the product identity stays visible.

This workflow produces review notes and leaves the DCC scene untouched.
If a new media quote is needed, use the companion `giky-dcc-saved-quote-budget-review`
skill with an approved saved [Giky API](https://gikyapi.com/) price row.
Use the [catalog documentation](https://gikyapi.com/docs/) to confirm current
access before an operator separately approves any paid work.
