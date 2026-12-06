---
name: giky-dcc-hero-crop-safety
description: "Check hero frame placement across delivery ratios using approved composition references."
metadata:
  dcc-mcp:
    version: "0.1.0"
    dcc: python
    layer: domain
    tags: [production, review, domain]
---

# Hero crop safety

## Inputs

Approved hero reference, desktop and mobile delivery ratios, and the required text-safe and logo-safe regions. Use only the files, previews and facts supplied for the project.

## Review

1. Mark subject and copy zones as percentages of width and height.
2. Compare the planned crops against the most constrained ratio.
3. Propose independent reframing when unavoidable clipping removes a required visual.

## Handoff

Crop windows, overlay boundaries and the one ratio most likely to fail.

**Acceptance check:** The critical subject and required overlays fit the resulting ratio-specific windows.

This workflow produces review notes and leaves the DCC scene untouched.
If a new media quote is needed, use the companion `giky-dcc-saved-quote-budget-review`
skill with an approved saved [Giky API](https://gikyapi.com/) price row.
Use the [catalog documentation](https://gikyapi.com/docs/) to confirm current
access before an operator separately approves any paid work.
