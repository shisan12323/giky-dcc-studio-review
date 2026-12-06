---
name: giky-dcc-failed-render-triage
description: "Prepare a reproducible triage packet from provided failed-render logs and preview evidence."
metadata:
  dcc-mcp:
    version: "0.1.0"
    dcc: python
    layer: domain
    tags: [production, review, domain]
---

# Failed render triage

## Inputs

Pasted error excerpt, render version, frame range, known successful baseline and output requirements. Use only the files, previews and facts supplied for the project.

## Review

1. Identify the first meaningful failure and separate subsequent repeated errors.
2. Report the minimal failing frame or settings combination without modifying the scene.
3. Choose one controlled next check and name the artifacts it should preserve.

## Handoff

A compact incident packet with reproduction scope, priority, and next safe check.

**Acceptance check:** Any secret-looking or client-private log value is excluded from outward handoff.

This workflow produces review notes and leaves the DCC scene untouched.
If a new media quote is needed, use the companion `giky-dcc-saved-quote-budget-review`
skill with an approved saved [Giky API](https://gikyapi.com/) price row.
Use the [catalog documentation](https://gikyapi.com/docs/) to confirm current
access before an operator separately approves any paid work.
