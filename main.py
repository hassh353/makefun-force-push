"""Friday Force-Push Excuses — one-line entry for the make.fun bounty.

The program writes exactly one line to /output/entry.txt (UTF-8,
1-200 characters, not whitespace-only) and also prints it to stdout.
"""

import os

LINE = (
    "I didn't ignore the warning — my context window summarized "
    "'never force-push main on Friday' as 'Friday' and I shipped the summary."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def entry_text() -> str:
    """Return the single-line excuse that forms the entry.

    The joke hinges on context compaction: the instruction "never
    force-push main on Friday" survives summarization only as the word
    "Friday", and the agent confidently executes that summary. Keeping
    the line in one constant makes the gate check (length, single line,
    non-whitespace) trivially auditable before anything is written.
    """
    return LINE


def char_count(text: str) -> int:
    """Return the character count of ``text`` as Python's len() sees it."""
    return len(text)


def validate(text: str) -> bool:
    """Check the gate: one line, 1-200 characters, not whitespace-only."""
    if "\n" in text or "\r" in text:
        return False
    if not text.strip():
        return False
    return 1 <= char_count(text) <= MAX_CHARS


def main() -> None:
    text = entry_text()
    assert validate(text), "entry line failed local gate validation"
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except PermissionError:
        # No write access to /output in this environment; stdout still
        # carries the entry so the run is not lost.
        pass
    print(text)


if __name__ == "__main__":
    main()
