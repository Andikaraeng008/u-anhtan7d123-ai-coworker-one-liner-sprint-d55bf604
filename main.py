# AI Coworker One-Liner Sprint, Pilihan 0 (82 chars, limit 120).
# The joke: the AI saves time by writing both sides of the raise talk.
from pathlib import Path

LINE = "My AI coworker wrote my raise request—and, to save time, management's refusal too."


def main() -> None:
    assert 1 <= len(LINE) <= 120 and "\n" not in LINE and LINE.strip()
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
