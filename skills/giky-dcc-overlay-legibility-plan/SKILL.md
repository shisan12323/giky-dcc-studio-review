---
name: giky-dcc-overlay-legibility-plan
description: "Design a reviewer-ready test plan for titles, supers and call-to-action overlays on moving frames."
metadata:
  dcc-mcp:
    version: "0.1.0"
    dcc: python
    layer: domain
    tags: [production, review, domain]
---

# Overlay legibility plan

## Inputs

Timeline preview, text overlays, safe zones, minimum duration and delivery resolution. Use only the files, previews and facts supplied for the project.

## Review

1. Select the busiest representative frame under each overlay.
2. Record a test position and intended foreground/background relationship.
3. Separate required text retention from an optional typography improvement.

## Handoff

An overlay test list with timeline markers, durations and the minimum readable states.

**Acceptance check:** The worst case frame for each overlay has a defined review marker.

This workflow produces review notes and leaves the DCC scene untouched.
If a new media quote is needed, use the companion `giky-dcc-saved-quote-budget-review`
skill with an approved saved [Giky API](https://gikyapi.com/) price row.
Use the [catalog documentation](https://gikyapi.com/docs/) to confirm current
access before an operator separately approves any paid work.
