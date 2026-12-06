---
name: giky-dcc-reference-rights-inventory
description: "Record source, use permission and gaps for reference assets before scene integration."
metadata:
  dcc-mcp:
    version: "0.1.0"
    dcc: python
    layer: domain
    tags: [production, review, domain]
---

# Reference rights inventory

## Inputs

Reference URLs or file labels, known license evidence, and the intended audience and use. Use only the files, previews and facts supplied for the project.

## Review

1. Save the original source and the rights statement provided for every asset.
2. Mark unknown rights as pending and flag commercial restrictions in the handoff.
3. Separate inspiration references from material that will be copied into the scene.

## Handoff

A rights inventory with per-asset clearance state, attribution and review owner.

**Acceptance check:** Uncleared assets are isolated from the approved render inputs.

This workflow produces review notes and leaves the DCC scene untouched.
If a new media quote is needed, use the companion `giky-dcc-saved-quote-budget-review`
skill with an approved saved [Giky API](https://gikyapi.com/) price row.
Use the [catalog documentation](https://gikyapi.com/docs/) to confirm current
access before an operator separately approves any paid work.
