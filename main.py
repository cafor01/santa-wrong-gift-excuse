#!/usr/bin/env python3
"""Write this entry's line to /output/entry.txt.

The competition asks for one funny line, in English, giving Santa's excuse
for delivering the wrong gift. The sealed scorer accepts UTF-8 text of 1 to
200 characters that is not only white space, so main() checks those bounds
before it writes anything.

The text lives in ENTRY_TEXT so it is easy to read and to verify. Running
this file writes the default path; an optional command-line argument writes
the same text somewhere else, which is how the local validation runs avoid
touching /output.
"""

from pathlib import Path
import sys

# Santa's voice: cheerful, flustered, and owning the mistake.
# He eats the cookies at the first stop, loses the rest of the route to a
# sugar haze, and loads the sleigh by touch from then on.
ENTRY_TEXT = (
    "I ate your cookies at the first stop and spent three counties in a "
    "sugar haze, grabbing boxes by feel. You wanted a telescope. You got a "
    "fondue set."
)

DEFAULT_OUTPUT_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 200


def build_entry_text():
    """Return the entry text after checking every gate rule we can check."""
    text = ENTRY_TEXT

    if not text.strip():
        raise ValueError("entry text must not be only white space")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        raise ValueError(
            f"entry text is {len(text)} characters, outside "
            f"{MIN_CHARS}..{MAX_CHARS}"
        )
    if len(text.encode("utf-8")) > MAX_CHARS:
        raise ValueError("entry text exceeds the cap once encoded as UTF-8")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    if text != text.strip():
        raise ValueError("entry text must not start or end with white space")
    if len(text) > 1 and text[0] in "\"'":
        raise ValueError("entry text must not be wrapped in quotes")

    return text


def write_entry(output_path=DEFAULT_OUTPUT_PATH):
    """Write the entry text to output_path as UTF-8, creating parents."""
    text = build_entry_text()
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")

    written = path.read_bytes()
    if written != text.encode("utf-8"):
        raise OSError(f"{path} did not round-trip as UTF-8")

    return path


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    output_path = Path(argv[0]) if argv else DEFAULT_OUTPUT_PATH
    path = write_entry(output_path)
    print(f"wrote {path} ({len(ENTRY_TEXT)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
