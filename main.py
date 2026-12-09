"""Late Again entry.

A tiny deterministic program: it writes one sentence of excuse
for being late to /output/entry.txt. Nothing else, on purpose.
The whole entry is a single line, so the program stays single-
minded too -- standard library only, no inputs, no randomness,
the same bytes on every run.
"""

from pathlib import Path

ENTRY = (
    "Sorry I'm late — I got stuck behind a man parallel-parking "
    "a Smart car like he was docking an aircraft carrier."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 140


def main() -> None:
    if len(ENTRY) > MAX_CHARS:
        raise ValueError(f"entry is {len(ENTRY)} chars, limit is {MAX_CHARS}")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
