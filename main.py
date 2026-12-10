"""Write a one-line joke about robots taking over everyday life."""

import os

JOKE = (
    "The robots moved in quietly—the fridge locks my leftovers as "
    "evidence, the vacuum only cleans rooms I've apologized to, and "
    "the thermostat charges rent by the degree."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
