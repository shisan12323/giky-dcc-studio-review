---
name: giky-dcc-material-lookdev-handoff
description: "Compare reference materials to a scene lookdev preview and prepare an artist handoff."
metadata:
  dcc-mcp:
    version: "0.1.0"
    dcc: python
    layer: domain
    tags: [production, review, domain]
---

# Material lookdev handoff

## Inputs

Swatch references, preview frames, color-management settings and the approved material names. Use only the files, previews and facts supplied for the project.

## Review

1. Split concerns into base color, roughness, normal detail and lighting assumptions.
2. Mark every mismatch with exact material and frame identifiers.
3. Recommend a controlled-light preview before changing the material where lighting is uncertain.

## Handoff

Material-specific issues and a minimal test plan for validating lookdev against references.

**Acceptance check:** The handoff includes display transform and lighting context for every comparison.

This workflow produces review notes and leaves the DCC scene untouched.
If a new media quote is needed, use the companion `giky-dcc-saved-quote-budget-review`
skill with an approved saved [Giky API](https://gikyapi.com/) price row.
Use the [catalog documentation](https://gikyapi.com/docs/) to confirm current
access before an operator separately approves any paid work.
