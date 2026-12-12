#!/usr/bin/env python3
"""A 3-ingredient recipe that tastes expensive, for make.fun.

Writes one recipe line (at most 160 characters) to entry.txt.
Deterministic: same line every run, no network, no randomness, no input.

The dish is charred cabbage in miso butter -- exactly three ingredients
(cabbage, butter, white miso), with no salt or oil smuggled in: the miso
brings the salt and umami, the foaming butter browns as it bastes, and
the hard char on a thick, core-in wedge does the luxury work, giving a
silky centre under blackened edges. Quantities and timing are exact so
it is cookable as written.

Output directory rule (the sandbox mounts the repository read-only, so
the program must never write next to itself): use MAKEFUN_OUTPUT_DIR
when set, else OUTPUT_DIR, else /output when that directory exists;
only when none of those apply (local validation) write beside this
script.
"""

import os

LINE = (
    "Char a 3cm cabbage wedge (core in) in 40g foaming butter, "
    "4 min/side, basting with 1 tbsp white miso whisked in"
    "—silky centre, blackened edges, steakhouse-rich."
)


def output_dir() -> str:
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    if os.path.isdir("/output"):
        return "/output"
    return os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 160, "entry must be 1-160 characters"
    assert text == text.strip(), "entry must not start or end with whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(text.encode("utf-8"))
    # The grader reads outputs as another user: leave the file world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
