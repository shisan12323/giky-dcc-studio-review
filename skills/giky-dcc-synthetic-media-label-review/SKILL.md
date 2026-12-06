---
name: giky-dcc-synthetic-media-label-review
description: "Document when concept references, generated previews and approved assets need distinct review labels."
metadata:
  dcc-mcp:
    version: "0.1.0"
    dcc: python
    layer: domain
    tags: [production, review, domain]
---

# Synthetic media label review

## Inputs

Asset list, intended placement, known provenance and platform disclosure requirements supplied by the team. Use only the files, previews and facts supplied for the project.

## Review

1. Identify factual claims about the subject, capture method and production stage.
2. Keep unknown provenance separate from assets known to be synthetic.
3. Propose a clear viewer-facing label where generated or concept material could be mistaken for a final asset.

## Handoff

Asset classification, review labels and a list of cases the owner must resolve.

**Acceptance check:** Every disclosure recommendation is tied to evidence and placement.

This workflow produces review notes and leaves the DCC scene untouched.
If a new media quote is needed, use the companion `giky-dcc-saved-quote-budget-review`
skill with an approved saved [Giky API](https://gikyapi.com/) price row.
Use the [catalog documentation](https://gikyapi.com/docs/) to confirm current
access before an operator separately approves any paid work.
