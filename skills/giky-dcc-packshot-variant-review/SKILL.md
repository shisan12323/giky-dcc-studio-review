---
name: giky-dcc-packshot-variant-review
description: "Track fixed and changing features across product packshot variants before review."
metadata:
  dcc-mcp:
    version: "0.1.0"
    dcc: python
    layer: domain
    tags: [production, review, domain]
---

# Packshot variant consistency

## Inputs

Approved hero packshot, variant identifiers, swatches and product dimensions. Use only the files, previews and facts supplied for the project.

## Review

1. List camera angle, scale, shadow direction and details that are locked across variants.
2. Map each approved colorway to a separate visual reference and output name.
3. Flag crops that hide hardware or simulate nonexistent product attributes.

## Handoff

A variant matrix with locked attributes and a one-to-one mapping between files and approved SKUs.

**Acceptance check:** Each thumbnail maps to a known variant and the locked attributes match the hero.

This workflow produces review notes and leaves the DCC scene untouched.
If a new media quote is needed, use the companion `giky-dcc-saved-quote-budget-review`
skill with an approved saved [Giky API](https://gikyapi.com/) price row.
Use the [catalog documentation](https://gikyapi.com/docs/) to confirm current
access before an operator separately approves any paid work.
