---
name: giky-dcc-layer-parallax-plan
description: "Prepare a multi-layer reference image for editable parallax without claiming geometry accuracy."
metadata:
  dcc-mcp:
    version: "0.1.0"
    dcc: python
    layer: domain
    tags: [production, review, domain]
---

# Layer parallax plan

## Inputs

Source plate, intended camera movement, foreground subjects, background elements and protected regions. Use only the files, previews and facts supplied for the project.

## Review

1. Separate foreground, middle, and far reference layers with depth-order assumptions.
2. Flag regions that need fill when the camera moves.
3. Constrain motion where visible silhouettes or branding cannot be repaired safely.

## Handoff

A layer assignment, motion limits and fill-risk mask list.

**Acceptance check:** Occlusion gaps are identified before the artist animates the camera.

This workflow produces review notes and leaves the DCC scene untouched.
If a new media quote is needed, use the companion `giky-dcc-saved-quote-budget-review`
skill with an approved saved [Giky API](https://gikyapi.com/) price row.
Use the [catalog documentation](https://gikyapi.com/docs/) to confirm current
access before an operator separately approves any paid work.
