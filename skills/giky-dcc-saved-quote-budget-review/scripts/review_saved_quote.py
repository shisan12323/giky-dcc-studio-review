from decimal import Decimal
import re


DECIMAL = re.compile(r"[0-9]{1,9}(?:\.[0-9]{1,9})?\Z")


def amount(value, label):
    if not isinstance(value, str) or not DECIMAL.fullmatch(value):
        raise ValueError(f"{label} must be a nonnegative decimal string")
    return Decimal(value)


def count(value, label, lower, upper):
    if type(value) is not int or not lower <= value <= upper:
        raise ValueError(f"{label} must be an integer between {lower} and {upper}")
    return value


def main(
    unit,
    rate_usd,
    outputs,
    budget_usd,
    seconds_per_output="0",
    input_images_per_output=0,
    included_images_per_output=0,
    extra_image_fee_usd="0",
):
    try:
        rate = amount(rate_usd, "rate_usd")
        cap = amount(budget_usd, "budget_usd")
        seconds = amount(seconds_per_output, "seconds_per_output")
        fee = amount(extra_image_fee_usd, "extra_image_fee_usd")
        count(outputs, "outputs", 1, 2000)
        count(input_images_per_output, "input_images_per_output", 0, 100)
        count(included_images_per_output, "included_images_per_output", 0, 100)
        if unit == "second" and 0 < seconds <= 1200:
            base = rate * seconds * outputs
        elif unit == "output" and seconds == 0:
            base = rate * outputs
        else:
            raise ValueError("Choose output with zero seconds or second with a duration up to 1200")
        billed_images = max(input_images_per_output - included_images_per_output, 0) * outputs
        image_total = fee * billed_images
        total = base + image_total
        remaining = cap - total
        return {
            "success": True,
            "currency": "USD",
            "base_usd": format(base, "f"),
            "billable_images": billed_images,
            "input_image_fees_usd": format(image_total, "f"),
            "total_usd": format(total, "f"),
            "remaining_usd": format(remaining, "f"),
            "within_cap": remaining >= 0,
            "calculation": "recorded_quote_only",
        }
    except ValueError as error:
        return {"success": False, "error": str(error)}


if __name__ == "__main__":
    from dcc_mcp_core.skill import run_main
    from dcc_mcp_core.skills_helper import skill_entry

    run_main(skill_entry(main))
