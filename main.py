"""Your Game Character's One-Line Yelp Review of How You Play.

Prints the line and writes it to entry.txt in MAKEFUN_OUTPUT_DIR
(default /output), where the grader reads it.
"""

import os

LINE = (
    "Two stars: he respawned into the same lava eleven times, then "
    "left me AFK facing a wall while he went to make tea."
)


def main() -> None:
    print(LINE)
    try:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
