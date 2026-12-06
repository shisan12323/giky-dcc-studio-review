---
name: giky-dcc-delivery-render-matrix
description: "Map campaign deliverables to exact render settings, folders, review files and owners."
metadata:
  dcc-mcp:
    version: "0.1.0"
    dcc: python
    layer: domain
    tags: [production, review, domain]
---

# Delivery render matrix

## Inputs

Approved shot IDs, delivery platforms, scene revision, color space and required rollouts. Use only the files, previews and facts supplied for the project.

## Review

1. Give each output variant a unique filename and one format record.
2. Separate previews from publishable masters and require an explicit review state.
3. Group truly identical outputs without collapsing ratios or frame rates.

## Handoff

A deliverable manifest linking shot revision, color space, size, frame rate, and review owner.

**Acceptance check:** File names uniquely identify project, shot, variant and revision.

This workflow produces review notes and leaves the DCC scene untouched.
If a new media quote is needed, use the companion `giky-dcc-saved-quote-budget-review`
skill with an approved saved [Giky API](https://gikyapi.com/) price row.
Use the [catalog documentation](https://gikyapi.com/docs/) to confirm current
access before an operator separately approves any paid work.
