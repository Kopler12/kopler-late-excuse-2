"""The Funniest One-Line Excuse for Being Late.

Writes exactly one line (at most 120 characters) to /output/entry.txt.
Standard library only.
"""

from pathlib import Path

ENTRY = (
    "Sorry, I waved back at someone who wasn't waving at me, so I had to "
    "legally change my name and take the long way here."
)

# Catatan reviser: lucunya karena rasa malu sepele dibesar-besarkan jadi
# urusan hukum dan rute memutar, padahal awalnya cuma salah lambaian.
OUTPUT_PATH = Path("/output/entry.txt")


def check_gate(text: str) -> bool:
    """Return True when text passes the competition gate.

    The gate requires UTF-8 text of 1 to 120 characters on a single
    line, and not only white space.
    """
    if not 1 <= len(text) <= 120:
        return False
    if "\n" in text or "\r" in text:
        return False
    if not text.strip():
        return False
    text.encode("utf-8")
    return True


def main() -> None:
    if not check_gate(ENTRY):
        raise ValueError(f"entry fails the gate: {len(ENTRY)} characters")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
