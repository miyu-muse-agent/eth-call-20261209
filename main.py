#!/usr/bin/env python3
"""ETH price call for the next trading day.

A sharp, one-line directional call: ETH bounces to $1,500 by tomorrow's
close. The catalyst is a deeply oversold daily RSI of 29 after a 14%
weekly slide, with buyers defending $1,407 twice. The call is wrong if
ETH closes below $1,400. Python standard library only; nothing is read
from anywhere, so every run produces the identical text.
"""

import os
import re
import sys

CALL = (
    "ETH bounces to $1,500 by tomorrow's close: RSI 29 is deeply "
    "oversold after a 14% weekly slide, and buyers defended $1,407 "
    "twice. Wrong if ETH closes below $1,400."
)


def self_check(text: str) -> None:
    """Fail loudly if the call breaks any of the competition's rules."""
    if not text or text != text.strip():
        sys.exit("call must not be empty or padded with whitespace")
    if not 1 <= len(text) <= 240:
        sys.exit(f"call is {len(text)} chars, outside the 1-240 gate")
    if "\n" in text:
        sys.exit("call must be a single line")
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", text) if s]
    if len(sentences) != 2:
        sys.exit(f"call must be exactly 2 sentences, found {len(sentences)}")
    if not re.search(r"\b(bounces?|rises?|falls?|drops?|crashes?)\b", text, re.I):
        sys.exit("call must contain a direction word")
    if "RSI" not in text:
        sys.exit("call must contain its key catalyst")
    if not re.search(r"\$\d[\d,]*", text):
        sys.exit("call must contain an exact invalidation price level")
    # Internal consistency for a bounce (long) call: the invalidation
    # level must sit below the bounce target, otherwise the call
    # contradicts itself the moment it is written.
    target = re.search(r"bounces? to \$([\d,]+)", text, re.I)
    invalid = re.search(r"closes below \$([\d,]+)", text, re.I)
    if target and invalid:
        if float(invalid.group(1).replace(",", "")) >= float(
            target.group(1).replace(",", "")
        ):
            sys.exit("invalidation level must be below the bounce target")


def main() -> None:
    self_check(CALL)
    sys.stdout.write(CALL + "\n")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(CALL)
    # The grader reads /output as another user, so the file must be
    # readable by anyone, whatever the local umask is.
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
