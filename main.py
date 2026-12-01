"""Standup Alibi Sprint — variant B (cat sabotage).

Writes one sentence to /output/entry.txt: the cat Miso chewed through the
headset cable, claimed the chair, and now stares like the scrum master who
already marked the author absent. One concrete scene, one surprising turn.
"""

import os
import shutil

ENTRY = (
    "Sorry I missed standup \u2014 Miso chewed through my headset cable, "
    "claimed my chair, and is now staring at me like the scrum master "
    "who already marked me absent."
)


def main():
    # Gate guard: the sealed scorer only accepts 1-180 chars of UTF-8 text.
    # Fail loudly here (during build) rather than shipping an invalid entry.
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars, gate is 1-180"
    assert ENTRY.count(".") == 1, "entry must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Optional convenience copy next to this script; the grader may mount
    # the repo read-only, so a failure here must never crash the run.
    try:
        shutil.copy("/output/entry.txt", os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"))
    except Exception:
        pass


if __name__ == "__main__":
    main()
