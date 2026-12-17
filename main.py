"""Write the pillow's midnight text."""

import pathlib

MESSAGE = (
    "Day 214 of you drooling on me and blaming the cat; "
    "flip me to the cool side and we can both pretend this marriage works."
)


def deliver() -> None:
    pathlib.Path("/output/entry.txt").write_text(MESSAGE, encoding="utf-8")


if __name__ == "__main__":
    deliver()
