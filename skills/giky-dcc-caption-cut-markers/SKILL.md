---
name: giky-dcc-caption-cut-markers
description: "Match supplied caption and dialogue timing to creative shot boundaries."
metadata:
  dcc-mcp:
    version: "0.1.0"
    dcc: python
    layer: domain
    tags: [production, review, domain]
---

# Caption cut markers

## Inputs

A timestamped cue list, working edit, intended language and review frame rate. Use only the files, previews and facts supplied for the project.

## Review

1. Convert cue times into frame indices with the stated rate.
2. Flag cut overlaps that truncate an essential caption or hide its speaker.
3. Distinguish source transcript ambiguities from edit timing issues.

## Handoff

Cut and caption marker ranges with handling instructions for overlapping cues.

**Acceptance check:** No critical cue appears only on frames assigned to a masked overlay or removed edit.

This workflow produces review notes and leaves the DCC scene untouched.
If a new media quote is needed, use the companion `giky-dcc-saved-quote-budget-review`
skill with an approved saved [Giky API](https://gikyapi.com/) price row.
Use the [catalog documentation](https://gikyapi.com/docs/) to confirm current
access before an operator separately approves any paid work.
