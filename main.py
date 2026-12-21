"""Snooze excuse entry: therapist-ordered boundaries before coffee, until 6:15 AM."""
from pathlib import Path

# Five more minutes is not laziness here; it is a treatment plan.
TEXT = "Give me five more minutes until 6:15 AM, because my therapist said to set boundaries with anyone who screams at me before coffee."


def write_entry() -> Path:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(TEXT, encoding="utf-8")
    return target


if __name__ == "__main__":
    write_entry()
