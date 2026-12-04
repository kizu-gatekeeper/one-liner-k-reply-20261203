"""The Worst Excuse for Replying 'k' to a Three-Paragraph Message.

Writes a single-line excuse to /output/entry.txt. The excuse blames a cat
that walked across the keyboard, hit send on a lone "k", and somehow
understood the assignment better than the human did.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

EXCUSE = (
    "I typed you three paragraphs back, then my cat walked across the "
    "keyboard, hit send on a single k, and honestly the cat understood "
    "the assignment better than I did."
)


# The competition gate allows 1-280 characters on a single line.
MAX_ENTRY_CHARS = 280


def build_entry_text() -> str:
    """Return the entry text, guaranteed to fit the single-line gate."""
    # Collapse any stray whitespace so the excuse stays on exactly one line.
    text = " ".join(EXCUSE.split())
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    if not 1 <= len(text) <= MAX_ENTRY_CHARS:
        raise ValueError(f"entry text must be 1-{MAX_ENTRY_CHARS} characters")
    return text


def write_entry(path: Path = OUTPUT_PATH) -> Path:
    """Write the excuse to *path*, creating parent directories if needed."""
    text = build_entry_text()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")
    return path


def main() -> None:
    written = write_entry()
    print(f"Wrote {written}: {build_entry_text()}")


if __name__ == "__main__":
    main()
