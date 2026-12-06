---
name: giky-dcc-revision-delta-notes
description: "Prepare a change log from an earlier preview and a revised media cut."
metadata:
  dcc-mcp:
    version: "0.1.0"
    dcc: python
    layer: domain
    tags: [production, review, domain]
---

# Revision delta notes

## Inputs

Before and after previews, version IDs, issue list and delivery approval criteria. Use only the files, previews and facts supplied for the project.

## Review

1. Link each claimed change to a frame or shot comparison.
2. Record requests not addressed, and changes outside the request.
3. Highlight any reverted asset or delivery characteristic that affects approval.

## Handoff

Revision notes with resolved, deferred and newly introduced issues.

**Acceptance check:** Every claimed fix references visible before/after evidence when available.

This workflow produces review notes and leaves the DCC scene untouched.
If a new media quote is needed, use the companion `giky-dcc-saved-quote-budget-review`
skill with an approved saved [Giky API](https://gikyapi.com/) price row.
Use the [catalog documentation](https://gikyapi.com/docs/) to confirm current
access before an operator separately approves any paid work.
