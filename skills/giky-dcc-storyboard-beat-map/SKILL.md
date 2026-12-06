---
name: giky-dcc-storyboard-beat-map
description: "Map a prototype storyboard to shot durations and visual beats before opening an editor."
metadata:
  dcc-mcp:
    version: "0.1.0"
    dcc: python
    layer: domain
    tags: [production, review, domain]
---

# Storyboard beat map

## Inputs

Storyboard thumbnails, target duration, aspect ratio and ordered script beats. Use only the files, previews and facts supplied for the project.

## Review

1. Assign each thumbnail an observable change and a duration.
2. Flag missing coverage for any beat that depends on a previous image.
3. Compute the minimum and maximum duration for the first cut, including transitions.

## Handoff

Ordered shot IDs, clip windows and a list of transitions that still need coverage.

**Acceptance check:** The duration total fits the brief and every narrative beat has a shot.

This workflow produces review notes and leaves the DCC scene untouched.
If a new media quote is needed, use the companion `giky-dcc-saved-quote-budget-review`
skill with an approved saved [Giky API](https://gikyapi.com/) price row.
Use the [catalog documentation](https://gikyapi.com/docs/) to confirm current
access before an operator separately approves any paid work.
