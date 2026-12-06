---
name: giky-dcc-loop-seam-review
description: "Plan how to inspect motion continuity at the splice of a loopable backdrop."
metadata:
  dcc-mcp:
    version: "0.1.0"
    dcc: python
    layer: domain
    tags: [production, review, domain]
---

# Loop seam review

## Inputs

Start/end frame pair, intended duration, camera motion, recurring elements and frame rate. Use only the files, previews and facts supplied for the project.

## Review

1. Compare camera transform, lighting and moving props at the seam.
2. Identify a cut, crossfade, or hold only if the motion pattern supports it.
3. Record which seam frames a reviewer should step through one at a time.

## Handoff

A loop acceptance sheet with seam type, frame indices and reject signs.

**Acceptance check:** The seam avoids visible phase jumps in recurring objects and background motion.

This workflow produces review notes and leaves the DCC scene untouched.
If a new media quote is needed, use the companion `giky-dcc-saved-quote-budget-review`
skill with an approved saved [Giky API](https://gikyapi.com/) price row.
Use the [catalog documentation](https://gikyapi.com/docs/) to confirm current
access before an operator separately approves any paid work.
