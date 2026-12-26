"""Write the grilled cheese recipe to /output/entry.txt."""

import os

TEXT = "Spread mayo edge-to-edge on the outside of sourdough, layer sharp cheddar and mozzarella inside, griddle covered on low 3 min per side, then press 10 seconds for a lacy, shattering crust."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
