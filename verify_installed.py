from decimal import Decimal
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import subprocess
import sys


source = Path.cwd()
installed = Path(sys.argv[1])
skills = sorted((source / "skills").glob("*/SKILL.md"))
assert len(skills) == 20

def fingerprint(path):
    return sha256(path.read_bytes()).hexdigest()


for skill in skills:
    expected_name = skill.parent.name
    copies = [path for path in installed.glob("**/SKILL.md") if path.parent.name == expected_name]
    assert len(copies) == 1, (expected_name, copies)
    for original in skill.parent.rglob("*"):
        if original.is_file():
            installed_file = copies[0].parent / original.relative_to(skill.parent)
            assert fingerprint(installed_file) == fingerprint(original), installed_file
print("All 20 native marketplace skill installations match the publisher's exact file hashes")

tool, = installed.glob("**/scripts/review_saved_quote.py")
params = {"unit": "second", "rate_usd": "0.28", "seconds_per_output": "5",
          "outputs": 2, "budget_usd": "3", "input_images_per_output": 2,
          "included_images_per_output": 1, "extra_image_fee_usd": "0.012"}


def run(values):
    result = subprocess.run(
        [sys.executable, str(tool)], input=json.dumps(values), text=True, capture_output=True, timeout=15,
    )
    decoded = json.loads(result.stdout)
    data = decoded.get("context", {})
    return result.returncode, decoded, data


code, envelope, quote = run(params)
assert code == 0 and envelope["success"] is True, envelope
assert "total_usd" in quote, envelope
assert Decimal(quote["total_usd"]) == Decimal("2.824"), quote
assert Decimal(quote["remaining_usd"]) == Decimal("0.176")
assert quote["billable_images"] == 2 and quote["within_cap"] is True

code, envelope, quote = run({**params, "budget_usd": "2.8"})
assert code == 0 and quote["within_cap"] is False
assert Decimal(quote["remaining_usd"]) == Decimal("-0.024")

code, envelope, quote = run({**params, "rate_usd": "NaN"})
assert code == 1 and envelope["success"] is False

code, envelope, quote = run({**params, "unit": "output", "seconds_per_output": "0",
                             "input_images_per_output": 1})
assert code == 0 and Decimal(quote["total_usd"]) == Decimal("0.56") and quote["billable_images"] == 0

spec = spec_from_file_location("quote", tool)
module = module_from_spec(spec)
spec.loader.exec_module(module)
assert module.main(**{**params, "outputs": True})["success"] is False
assert module.main(**{**params, "seconds_per_output": "1201"})["success"] is False
print("The installed tool passed six saved-quote cases including the native DCC-MCP Core subprocess envelope")
