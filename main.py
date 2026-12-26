"""One line: what you mutter to the alarm clock when it rings."""
from pathlib import Path

LINE = (
    "Five more minutes and I'll skip breakfast, shower faster, "
    "and let tomorrow-me deal with being late."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
