"""Your Fridge Writes Your Dating Profile: one line, written by the fridge.

The harness runs this program and judges the text it leaves in
/output/entry.txt. The gate accepts UTF-8 text of 1 to 200 characters,
so the line is checked against that cap before it is written.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARACTERS = 200

# The fridge has watched this ritual for years and is now, reluctantly,
# vouching for the man in the only honest language a dating profile allows:
# turning a 2 a.m. habit into a selling point.
LINE = (
    "He opens me at 2 a.m. hoping new food has appeared, and he will "
    "bring that exact blind optimism to your situationship."
)


def check_line(line: str) -> str:
    """Return the line unchanged, or raise if it would fail the gate."""
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARACTERS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARACTERS} cap"
        )
    line.encode("utf-8")  # raises if the text is not encodable as UTF-8
    return line


def main() -> None:
    line = check_line(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")
    print(f"wrote {len(line)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
