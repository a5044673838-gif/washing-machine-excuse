"""Write the washing machine's one-line excuse to /output/entry.txt."""

from pathlib import Path

# Entry: 143 characters, 28 words (limit: 160 characters, one line).
ENTRY = (
    "Coins in every pocket, wet loads left in me overnight, always on cold: "
    "yes, I ate your left argyle sock — consider it my first paid spin cycle."
)


def main() -> None:
    assert "\n" not in ENTRY and len(ENTRY) <= 160
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
