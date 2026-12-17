#!/usr/bin/env python3
"""Kitchen Perfumery: An Inspired-by Libre Recipe

Writes entry.txt to $MAKEFUN_OUTPUT_DIR (default /output).
Runs gate checks before writing. Stdlib only.
"""
import os
import sys
from pathlib import Path

TEXT = (
    "Original inspired-by blend from public notes only, 30 g total in perfumer's alcohol:\n"
    "Top: lavender 1.4 g, mandarin 0.9 g, blackcurrant 0.5 g, petitgrain 0.4 g. Heart: lavender 0.8 g, orange blossom 0.7 g, jasmine 0.6 g. Base: musk 0.7 g, vanilla 0.6 g, cedar 0.5 g, ambergris accord 0.3 g. Perfumer's alcohol 22.6 g.\n"
    "Method: weigh base into a clean glass bottle, add heart, then top; swirl, add alcohol, cap. Rest in a dark cupboard 14 days, swirling daily; rest 48 hours more, then decant into a spray bottle. Bright lavender over warm vanilla - one spray first.\n"
    "Safety: patch-test on the inner elbow and wait 24 hours; do not use on broken skin, stop if irritation occurs."
)
MAX_CHARS = 800
MAX_WORDS = None
OUT_NAME = "entry.txt"  # handwritten dec17


def gate_error(text):
    if not text or not text.strip():
        return "empty text"
    if MAX_CHARS is not None and len(text) > MAX_CHARS:
        return f"text too long: {len(text)} > {MAX_CHARS} chars"
    if MAX_WORDS is not None and len(text.split()) > MAX_WORDS:
        return f"too many words: {len(text.split())} > {MAX_WORDS}"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return f"not valid utf-8: {exc}"
    return None


def write_entry(text, out_dir):
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / OUT_NAME
    tmp = out_dir / (OUT_NAME + ".tmp")
    payload = text + "\n"
    tmp.write_text(payload, encoding="utf-8")
    try:
        os.chmod(tmp, 0o644)
    except OSError:
        pass
    tmp.replace(target)
    if target.read_text(encoding="utf-8") != payload:
        raise RuntimeError("read-back verification failed")
    return target


def main():
    err = gate_error(TEXT)
    if err:
        print(f"gate check failed: {err}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = write_entry(TEXT, out_dir)
    print(f"wrote {path} ({len(TEXT)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
