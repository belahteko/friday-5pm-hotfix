"""Write the Friday 5 PM hotfix commit line to /output/entry.txt.

Falls back to a local entry.txt in the current working directory when
/output cannot be written (for example, during local testing).
"""

from pathlib import Path

# One hard instruction, then the hour that makes it urgent.
ENTRY = "fix(checkout): charge each card once; it's 5 PM Friday"


def main() -> None:
    assert 1 <= len(ENTRY) <= 100
    assert "\n" not in ENTRY
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
