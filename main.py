"""Emit one reusable cold-email subject-line formula."""

from pathlib import Path

TEXT = (
    "Formula: {metric} at {company} — {one specific cause}?\n"
    "Example: 12% checkout drop-off at Fern & Co — is it the address step?"
)


def main() -> None:
    assert len(TEXT.split()) < 40 and len(TEXT) <= 280
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(TEXT + "\n", encoding="utf-8")
    destination.chmod(0o644)


if __name__ == "__main__":
    main()
