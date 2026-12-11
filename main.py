from pathlib import Path

LINE = (
    "Swoosh 1/2 cup tahini whipped with 3 tbsp chickpea liquid; "
    "crisp 1 can drained, dried chickpeas 8 minutes in 3 tbsp chili crisp, "
    "pile on: silk, shatter, fire."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
