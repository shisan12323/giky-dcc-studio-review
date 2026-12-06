---
name: giky-dcc-approval-state-handoff
description: "Turn planned shot deliverables and costs into an explicit production handoff."
metadata:
  dcc-mcp:
    version: "0.1.0"
    dcc: python
    layer: domain
    tags: [production, review, domain]
---

# Approval state handoff

## Inputs

Shot list, named reviewers, current quotes, target deadline and known risks. Use only the files, previews and facts supplied for the project.

## Review

1. Give each review item a stage and a responsible person without inventing approval.
2. State which quote, source files and version the request covers.
3. List the earliest event that invalidates the current approval request.

## Handoff

A production handoff with stage, decision owner, evidence and invalidation conditions.

**Acceptance check:** Ready-for-review and approved-for-work are different documented states.

This workflow produces review notes and leaves the DCC scene untouched.
If a new media quote is needed, use the companion `giky-dcc-saved-quote-budget-review`
skill with an approved saved [Giky API](https://gikyapi.com/) price row.
Use the [catalog documentation](https://gikyapi.com/docs/) to confirm current
access before an operator separately approves any paid work.
