#!/usr/bin/env python3
"""One Packet, One Genius Upgrade entry.

Writes a single English sentence (at most 180 characters) naming the
best real-world upgrade for a packet of instant noodles to
/output/entry.txt, deterministically, using only the standard library.
"""

import os
import sys

# The chosen sentence: an emulsion of Japanese mayo and raw egg yolk,
# whisked in the bowl before the hot noodles go in, transforms thin
# instant broth into a glossy, tonkotsu-style cream. It is cheap,
# takes seconds, needs no extra cooking, and changes the texture of
# the whole bowl rather than merely adding a topping.
ENTRY_SENTENCE = (
    "Whisk Japanese mayo and a raw egg yolk in your bowl, then pour "
    "in the steaming noodles so the broth emulsifies into glossy, "
    "tonkotsu-rich cream that clings to every strand."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 180


def validate(sentence: str) -> str:
    """Return the sentence unchanged if it passes the entry gate."""
    text = sentence.strip()
    if not text:
        raise ValueError("entry sentence is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry sentence is {len(text)} characters, over {MAX_CHARS}"
        )
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    # Round-trip through UTF-8 so encoding problems fail loudly here.
    text.encode("utf-8").decode("utf-8")
    return text


def write_entry(sentence: str, output_path: str = OUTPUT_PATH) -> str:
    """Write the validated sentence to output_path and return it."""
    text = validate(sentence)
    parent = os.path.dirname(output_path)
    if parent and not os.path.isdir(parent):
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    # Only the file we created may be chmodded; never the /output
    # directory itself, which belongs to the grader environment.
    try:
        os.chmod(output_path, 0o644)
    except OSError:
        pass
    return text


def main() -> int:
    try:
        write_entry(ENTRY_SENTENCE)
    except (OSError, ValueError) as exc:
        print(f"failed to write entry: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
