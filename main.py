"""Your Cat's One-Line Review of Your Life Choices.

The cat reviews the human the way cats review everything: by what
the human's career, hours, money and love life cost the cat, and by
the one practical reason the arrangement is allowed to continue.
"""

from pathlib import Path

# Star rating first, then the ledger of bad trades, then the verdict:
# the human survives on a single technicality, opposable thumbs.
LINE = (
    "\u2605\u2605\u2606\u2606\u2606 \u2014 He trades sleep for deadlines, "
    "money for rent, and dignity for a girl who texts 'k'; I keep him "
    "only because the tin opener cruelly requires thumbs."
)

MAX_CHARS = 199


def output_path() -> Path:
    """Return the grader path, falling back to a local folder."""
    grader_dir = Path("/output")
    if grader_dir.is_dir():
        return grader_dir / "entry.txt"
    local_dir = Path("output")
    local_dir.mkdir(parents=True, exist_ok=True)
    return local_dir / "entry.txt"


def main() -> None:
    # Gate guard: one non-empty line inside the 1-199 character cap.
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    path = output_path()
    path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
