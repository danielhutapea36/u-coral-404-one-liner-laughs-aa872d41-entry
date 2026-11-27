#!/usr/bin/env python3
"""One-Liner Laughs — make.fun entry.

Writes one joke, a single funny line, to /output/entry.txt.
Deterministic by design: stdlib only, no network, no randomness,
no clock reads. Two runs produce byte-identical output.

The joke: a washing machine's "quick wash" takes 47 minutes, and
the speaker has stopped believing in words. The setup is a
universal domestic lie — a cycle labelled "quick" that runs for
nearly an hour — and the payoff escalates past the appliance into
an existential crisis about language itself. The humour lands in
the jump: from a slow washing machine to no longer trusting words
at all.
"""

import os

# The joke is a single constant so the line stays visible in the
# code: the joke is the line itself, and nothing is assembled
# around it.
_JOKE = "My washing machine's 'quick wash' takes 47 minutes. I have stopped believing in words."

MAX_JOKE_CHARS = 200  # competition ceiling for the single line


def build_joke() -> str:
    """Return the one joke to enter.

    The result must be exactly one line of 1 to 200 characters:
    a stray newline in it would silently break the entry format,
    so fail loudly instead of writing a malformed file. It must
    also be more than white space: the gate refuses a file that
    is only white space.
    """
    joke = _JOKE
    if not joke.strip():
        raise ValueError("joke must not be only white space")
    if joke != joke.strip():
        raise ValueError("joke must not start or end with white space")
    if "\n" in joke or "\r" in joke:
        raise ValueError("joke must be a single line")
    return joke


def resolve_output_path() -> str:
    """Return the path of the file the joke is written to.

    The kit sets MAKEFUN_OUTPUT_DIR for the run; when it is absent
    we fall back to the conventional ``/output`` directory so the
    program still behaves the same way when run by hand.
    """
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(output_dir, "entry.txt")


def main() -> None:
    """Write the joke to the output file, with no trailing newline.

    The gate requires 1 to 200 characters of UTF-8 text, so the
    joke is validated here before it is written: one line, no
    leading or trailing white space, and within the limit. After
    writing, the file is read back and its character count
    re-checked, so a truncated or altered write fails loudly
    instead of shipping a bad entry.
    """
    joke = build_joke()
    if not 1 <= len(joke) <= MAX_JOKE_CHARS:
        raise ValueError("joke must be 1 to 200 characters")
    output_path = resolve_output_path()
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(joke)
    with open(output_path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != joke:
        raise ValueError("written joke does not match the built joke")
    if not 1 <= len(written) <= MAX_JOKE_CHARS:
        raise ValueError("written joke is outside 1 to 200 characters")


if __name__ == "__main__":
    main()
