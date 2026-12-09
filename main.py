from pathlib import Path

ENTRY = (
    "At midnight, toss the hot noodles with one heaped spoon of XO sauce"
    "\u2014dried scallop, shrimp and chili in glossy oil\u2014"
    "until every strand is brick-red, savory, restaurant-grade."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
