"""One excuse for being late, every word of it defensible."""

import os

# The route was shorter on the map. The map was optimistic.
EXCUSE = "Sorry I'm late: I took the shortcut, which is how I found out it isn't one."


def main() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
