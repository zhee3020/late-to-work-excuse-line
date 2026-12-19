"""Late-to-work excuse, one line, elevator edition."""

import os

ENTRY_TEXT = (
    "Sorry I'm late: my building's elevator held a staff meeting "
    "on every floor and made me take the minutes."
)


def validate(text: str) -> None:
    assert text.strip(), "blank entry"
    assert 1 <= len(text) <= 160, "gate: 1-160 chars"
    assert "\n" not in text, "gate: single line"


def write_entry() -> None:
    validate(ENTRY_TEXT)
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(target_dir, exist_ok=True)
        destination = os.path.join(target_dir, "entry.txt")
        with open(destination, "w", encoding="utf-8") as handle:
            handle.write(ENTRY_TEXT)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
