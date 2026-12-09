from pathlib import Path

TEXT = (
    "Melt one Japanese curry-roux cube into the hot broth, stir 30 seconds, "
    "and thin salty soup becomes glossy, spice-dark, restaurant-grade "
    "curry ramen coating every strand."
)


def write_entry() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
