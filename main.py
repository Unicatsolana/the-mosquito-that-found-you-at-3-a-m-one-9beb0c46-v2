"""Write the mosquito's one smug line to /output/entry.txt."""

import re
from pathlib import Path

LINE = (
    "3:04 a.m. under your bedroom blanket, I bit your left shin. "
    "You blamed the cat. I let you."
)


def main() -> None:
    # Revision for repo the-mosquito-that-found-you-at-3-a-m-one-9beb0c46-v2.
    assert LINE.startswith("3:04 a.m."), "opening time changed"
    assert len(LINE) <= 100, len(LINE)
    assert "\n" not in LINE
    # Required elements: a specific time, a place, and the bite.
    assert re.search(r"\b\d{1,2}:\d{2}\s*a\.m\.", LINE), "missing time"
    assert "bedroom" in LINE.lower(), "missing place"
    assert re.search(r"\bbit\b.*\bshin\b", LINE.lower()), "missing bite"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
