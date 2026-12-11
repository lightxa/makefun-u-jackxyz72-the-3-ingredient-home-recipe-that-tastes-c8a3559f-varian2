"""Three-ingredient recipe entry, written as a validated single line."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 160

# The entry is assembled from its three ingredient beats so the
# structure mirrors the recipe: sauce, crisped chickpeas, finish.
BEATS = (
    "Swoosh 1/2 cup tahini whipped with 3 tbsp chickpea liquid; ",
    "crisp 1 can drained, dried chickpeas 8 minutes in 3 tbsp chili crisp, ",
    "pile on: silk, shatter, fire.",
)


def compose_entry() -> str:
    """Join the beats into the final one-line entry."""
    return "".join(BEATS)


def validate(entry: str) -> str:
    """Enforce the competition contract before anything is written."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.strip():
        raise ValueError("entry must not be empty")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit is {MAX_CHARS}")
    return entry


def main() -> None:
    entry = validate(compose_entry())
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
