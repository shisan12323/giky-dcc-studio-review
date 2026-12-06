import json
from pathlib import Path


root = Path(__file__).resolve().parent
workflows = json.loads((root / "workflow-index.json").read_text())
assert len(workflows) == len({item["id"] for item in workflows}) == 20

for record in workflows:
    slug = "giky-dcc-" + record["id"]
    path = root / "skills" / slug / "SKILL.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    metadata = [
        "---",
        f"name: {slug}",
        f"description: {json.dumps(record['description'], ensure_ascii=False)}",
        "metadata:",
        "  dcc-mcp:",
        '    version: "0.1.0"',
        "    dcc: python",
        "    layer: domain",
        "    tags: [production, review, domain]",
    ]
    if record["id"] == "saved-quote-budget-review":
        metadata.append("    tools: tools.yaml")
    work = "\n".join(f"{i}. {step}" for i, step in enumerate(record["work"], 1))
    path.write_text("\n".join(metadata) + f"""
---

# {record["title"]}

## Inputs

{record["input"]} Use only the files, previews and facts supplied for the project.

## Review

{work}

## Handoff

{record["output"]}

**Acceptance check:** {record["check"]}

This workflow produces review notes and leaves the DCC scene untouched.
If a new media quote is needed, use the companion `giky-dcc-saved-quote-budget-review`
skill with an approved saved [Giky API](https://gikyapi.com/) price row.
Use the [catalog documentation](https://gikyapi.com/docs/) to confirm current
access before an operator separately approves any paid work.
""", encoding="utf-8")
