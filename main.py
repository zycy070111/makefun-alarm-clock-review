"""Why this review lands: everybody negotiates with the snooze button.

A good one-line review should sound like a verdict from someone who
lost the argument at 6:30 a.m. and is still a little bitter about it
by breakfast. So the clock gets praised for exactly the thing that
makes it unbearable — it simply refuses to be ignored.
"""

import os
from pathlib import Path

REVIEW = (
    "Five stars: this alarm clock ended my snooze-button era by "
    "sounding like a fire drill rehearsing inside a metal trash can."
)


def emit() -> Path:
    if len(REVIEW) > 140:
        raise AssertionError(f"review runs {len(REVIEW)} chars, cap is 140")
    assert REVIEW.startswith("Five stars"), "a review needs its verdict up front"
    assert "\n" not in REVIEW, "one line means one line"
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(REVIEW + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    written = emit()
    print(REVIEW)
    print(f"[{len(REVIEW)} chars -> {written}]")
