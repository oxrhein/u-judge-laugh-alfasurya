"""Make the AI Judge Laugh — make.fun entry.

Writes one office-life joke, a single line under 200 characters, to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output/entry.txt``).

The joke: hitting reply-all to escape a thread only summons forty more
reply-alls — the inbox equivalent of leaving a meeting by scheduling
another meeting about leaving.
"""

import os

# The entry line. One breath, one concrete scene, twist in the last
# words: the escape attempt is exactly what multiplies the thing
# being escaped from.
JOKE_LINE = (
    "I hit reply-all to ask to be removed from the thread, "
    "and forty people replied-all to agree with me."
)


def joke_line():
    """Return the single joke line for the entry."""
    return JOKE_LINE


def main():
    line = joke_line()
    if not line.strip() or not 1 <= len(line) <= 200:
        raise SystemExit(
            "entry line must be 1-200 non-blank chars, got %d" % len(line)
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
