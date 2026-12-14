"""Write one late excuse: a toddler, a fridge, and a missing left shoe.

The bounty gate accepts UTF-8 text of 1 to 140 characters in
``entry.txt``. This program keeps the whole joke in one constant,
checks that constant against the gate before writing anything, and
then writes exactly those bytes -- no trailing newline, no input,
no randomness, and no network.
"""

import os
from pathlib import Path


EXCUSE = (
    "Sorry I'm late — my toddler hid my left shoe in the fridge "
    "again, so apparently that's where shoes live now."
)

MIN_CHARACTERS = 1
MAX_CHARACTERS = 140


def check_gate(text: str) -> None:
    """Raise if the excuse would fail the bounty's text gate."""
    if not MIN_CHARACTERS <= len(text) <= MAX_CHARACTERS:
        raise ValueError(
            f"excuse is {len(text)} characters; "
            f"the gate allows {MIN_CHARACTERS} to {MAX_CHARACTERS}"
        )
    if not text.strip():
        raise ValueError("excuse must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must stay on one line")
    if any(ord(char) < 0x20 or ord(char) == 0x7F for char in text):
        raise ValueError("excuse must not contain control characters")
    text.encode("utf-8").decode("utf-8")


def output_path() -> Path:
    """Return where entry.txt belongs for this run."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    directory = Path(configured) if configured else Path("/output")
    return directory / "entry.txt"


def main() -> None:
    check_gate(EXCUSE)
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    staging = destination.with_suffix(".txt.tmp")
    staging.write_text(EXCUSE, encoding="utf-8")
    staging.replace(destination)


if __name__ == "__main__":
    main()
