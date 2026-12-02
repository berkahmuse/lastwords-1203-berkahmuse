"""Last words of a phone battery at one percent.

Deterministic entry: writes exactly one line to /output/entry.txt.
The angle is a dimming screen over a photo and an unsent apology,
ending on the charging cord hiding in the owner's bag.
"""

from pathlib import Path

LINE = (
    "As my screen dims over her photo and your unsent 'sorry,' "
    "tell the cord in your bag it can stop pretending to be lost now."
)


def main() -> None:
    # Gate: one UTF-8 line, 1-200 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200
    assert LINE.strip()
    assert "\n" not in LINE
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        local = Path("output")
        local.mkdir(parents=True, exist_ok=True)
        (local / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
