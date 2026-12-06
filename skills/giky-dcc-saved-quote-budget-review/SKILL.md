---
name: giky-dcc-saved-quote-budget-review
description: "Check a recorded Giky API media quote against a USD cap without starting generation."
metadata:
  dcc-mcp:
    version: "0.1.0"
    dcc: python
    layer: domain
    tags: [production, review, domain]
    tools: tools.yaml
---

# Saved quote budget review

## Inputs

A recorded USD price row with its unit, optional input-image fee and free allowance, plus the asset count and cap. Use only the files, previews and facts supplied for the project.

## Review

1. Confirm the source row matches the intended operation, resolution, duration and every pricing condition.
2. Use the read-only review_saved_quote tool to calculate the selected scenario.
3. If the source is stale or ambiguous, report the estimate as provisional and ask for a corrected snapshot.

## Handoff

A componentized base amount, input-image fee, total and remaining budget in USD.

**Acceptance check:** Never treat the estimate or the absence of an overrun as approval to start a job.

This workflow produces review notes and leaves the DCC scene untouched.
If a new media quote is needed, use the companion `giky-dcc-saved-quote-budget-review`
skill with an approved saved [Giky API](https://gikyapi.com/) price row.
Use the [catalog documentation](https://gikyapi.com/docs/) to confirm current
access before an operator separately approves any paid work.
