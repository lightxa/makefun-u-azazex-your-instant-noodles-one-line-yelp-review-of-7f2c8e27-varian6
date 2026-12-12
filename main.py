"""One-line Yelp review spoken by a single pack of instant noodles.

Angle for this variant: the owner calls the 2 a.m. packet a cheat meal,
but the unopened protein powder and the gym bag used as a door prop say
the packet is the only part of the fitness plan that ever happens.
"""

from pathlib import Path

MAX_CHARS = 199
OUTPUT_PATH = Path("/output/entry.txt")

# Star rating first, as a Yelp review would, then one exact night:
# the hour, the untouched protein powder, the gym bag holding the door.
RATING = "★★☆☆☆"
NIGHT = (
    "Boiled at 2:11am beside still-unopened protein powder, "
    "with his gym bag propping the door, "
    'I got called a "cheat meal" for the fourth Tuesday running.'
)

# The turn: four Tuesdays in, the exception has become the routine.
TURN = "Sir, I'm not the cheat. I'm the program."


def compose_line() -> str:
    """Assemble the single review line exactly as judged."""
    return f"{RATING} {NIGHT} {TURN}"


def validate(line: str) -> None:
    """Mirror the sealed gate: UTF-8, one line, 1 to 199 characters."""
    assert line.strip(), "entry must not be blank"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= MAX_CHARS, (
        f"entry is {len(line)} chars, cap is {MAX_CHARS}"
    )
    line.encode("utf-8")


def write_entry(line: str) -> Path:
    """Write to /output/entry.txt, falling back to a local output dir."""
    for target in (OUTPUT_PATH, Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(line, encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or output/")


def main() -> None:
    line = compose_line()
    validate(line)
    write_entry(line)
    print(line)
    print(len(line))


if __name__ == "__main__":
    main()
