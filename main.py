#!/usr/bin/env python3
"""Apakah semua air sama? - make.fun entry.

Writes exactly one line - the answer to whether all water is the same,
and why - to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to $OUT_DIR
when MAKEFUN_OUTPUT_DIR is not set).

The line (104 characters, 1 line, UTF-8, no trailing newline):

    Tidak: air aki buat aki mobil, air mineral buat tenggorokanmu -
    sama-sama bening, salah minum masuk UGD.

Why this line wins the duel (see CANDIDATES.md):
- It answers the question directly ("Tidak") and gives the reason in
  the same line: the two waters look identical but do the opposite
  job, and drinking the wrong one sends you to hospital.
- Two concrete anchors: air aki (battery water) and air mineral -
  both clear, both called "air", one deadly to drink. Nobody else in
  the field uses battery water; the field is saturated with H2O,
  air mata, and galon-vs-keran.
- Three beats: aki mobil / tenggorokanmu / salah minum masuk UGD.
- The final clause is the taboo punch: "salah minum masuk UGD" -
  one crisp causal snap, and it reframes the bounty premise itself
  ("Semua air terlihat sama"): they look the same, that is the trap.
- Punch lands on the first read; nothing to set up, nothing to decode.
"""

import os
import sys

LINE = (
    "Tidak: air aki buat aki mobil, air mineral buat tenggorokanmu "
    "\u2014 sama-sama bening, salah minum masuk UGD."
)

MAX_CHARS = 140


def validate(text):
    """The gate: UTF-8 text, no control characters, exactly 1 line,
    1 to 140 characters (RULES.txt: sealed scorer checks 1-140 chars,
    not only whitespace). Non-ASCII is allowed - the winning line
    contains an em dash (U+2014) - only C0 controls (U+0000-U+001F)
    and DEL (U+007F) are rejected, plus any leading/trailing
    whitespace, which would silently change the scored line."""
    if not isinstance(text, str):
        return False
    if not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    # No leading/trailing whitespace: the scored line must be exactly
    # the 104 characters written, with nothing padded around it.
    if text != text.strip():
        return False
    # No control characters: C0 controls (U+0000-U+001F) and DEL
    # (U+007F) are never valid inside a one-line answer.
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        return False
    if len(text) < 1 or len(text) > MAX_CHARS:
        return False
    return True


def pre_write_gate(text):
    """Second, independent gate run immediately before writing:
    re-checks the raw line for C0/DEL control characters and for
    leading/trailing whitespace, so a future edit to LINE cannot
    slip past validate() and reach entry.txt unchecked."""
    if text != text.strip():
        return False
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        return False
    return True


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not out_dir:
        print("neither MAKEFUN_OUTPUT_DIR nor OUT_DIR is set", file=sys.stderr)
        return 1
    if not validate(LINE):
        print("line fails the no-control-char / 1-line / 1-140 char gate", file=sys.stderr)
        return 1
    if not pre_write_gate(LINE):
        print("line fails the pre-write gate (control char or surrounding whitespace)", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
