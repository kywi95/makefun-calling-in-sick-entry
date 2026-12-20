"""One Line: The Funniest Excuse for Calling in Sick — entry program.

Prints the one-line entry to stdout and writes it to
/output/entry.txt for the bounty gate. A pulled rib, and a cat
serving as a tiny, furry doctor's note.
"""

import os

# Escalation in three beats: the cough, the rib, then the cat
# delivering the verdict no manager can argue with.
ENTRY = (
    "Can't come in: I coughed, pulled a rib, and my cat is sitting "
    "on my chest like a tiny, furry doctor's note."
)
MAX_CHARS = 140


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, "entry must fit the 140-char limit"
    assert "\n" not in ENTRY, "entry must stay on one line"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
