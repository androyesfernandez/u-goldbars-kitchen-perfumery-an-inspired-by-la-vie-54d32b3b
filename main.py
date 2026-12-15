#!/usr/bin/env python3
"""Validated writer for a La Vie Est Belle-inspired kitchen perfumery entry."""

import os
import re
import sys
from pathlib import Path

ENTRY = """La Vie Est Belle-inspired kitchen spray, 30.00g at 20% (original, public notes only)
Top accords: pear 0.80g, blackcurrant 0.50g. Heart: iris 1.00g, jasmine 0.70g, orange blossom 0.60g. Base: praline 1.00g, vanilla 0.70g, patchouli 0.40g, tonka bean 0.30g. Carrier: perfumer's alcohol 24.00g. Total 30.00g; accords 6.00g.
Use cosmetic-grade accords. Tare amber glass bottle on 0.01g scale; add base, heart, then top; pour alcohol, cap, shake 60 seconds, label date. Macerate 4 weeks cool/dark: shake daily week 1, then weekly. Rest 48 hours, decant to spray bottle. Bright pear-currant over powdery iris florals, drying to praline-vanilla warmth.
Safety: patch-test inner elbow, wait 24 hours, stop if irritation occurs."""

REQUIRED_NOTES = (
    "blackcurrant",
    "pear",
    "iris",
    "jasmine",
    "orange blossom",
    "praline",
    "vanilla",
    "patchouli",
    "tonka",
)

# Ingredients whose weighed amounts must add up to the full batch.
INGREDIENTS = (
    "pear",
    "blackcurrant",
    "iris",
    "jasmine",
    "orange blossom",
    "praline",
    "vanilla",
    "patchouli",
    "tonka bean",
    "perfumer's alcohol",
)


def validate(text: str) -> None:
    """Raise ValueError with a clear message if the entry breaks any rule."""
    if not 1 <= len(text) <= 800:
        raise ValueError(f"entry must be 1-800 characters, got {len(text)}")

    if text.endswith("\n"):
        raise ValueError("entry must not end with a trailing newline")

    lowered = text.lower()
    missing = [note for note in REQUIRED_NOTES if note not in lowered]
    if missing:
        raise ValueError(f"missing required notes: {', '.join(missing)}")

    total = 0.0
    for name in INGREDIENTS:
        match = re.search(rf"{re.escape(name)}\s+(\d+\.\d{{2}})g", lowered)
        if match is None:
            raise ValueError(f"could not parse a gram amount for {name!r}")
        total += float(match.group(1))
    if round(total, 2) != 30.00:
        raise ValueError(f"ingredient amounts must sum to 30.00g, got {total:.2f}g")

    # The nine accords alone are 6.00g, i.e. 20% of the 30.00g batch;
    # checking this separately catches a carrier/accord swap that would
    # still pass the total above.
    carrier = float(
        re.search(r"perfumer's alcohol\s+(\d+\.\d{2})g", lowered).group(1)
    )
    accords = round(total - carrier, 2)
    if accords != 6.00:
        raise ValueError(f"accords must sum to 6.00g (20%), got {accords:.2f}g")

    last_line = text.rsplit("\n", 1)[-1].lower()
    if "patch-test" not in last_line:
        raise ValueError("last line must contain the patch-test safety note")


def output_path() -> Path:
    """Prefer OUTPUT_DIR, then /output, then the current directory."""
    configured = os.environ.get("OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    return Path("/output/entry.txt")


def write_entry(text: str) -> Path:
    target = output_path()
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8", newline="")
        return target
    except OSError:
        if os.environ.get("OUTPUT_DIR"):
            raise
        fallback = Path("./entry.txt")
        fallback.write_text(text, encoding="utf-8", newline="")
        return fallback


def main() -> int:
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"validation failed: {exc}", file=sys.stderr)
        return 1
    written = write_entry(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {written}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
