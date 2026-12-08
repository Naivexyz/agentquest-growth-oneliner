#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea -- one sentence -- to /output/entry.txt.
The idea: gate AgentQuest's rarest badge behind a 30-day check-in streak
and make the streak visible on every profile, so the daily check-in
becomes the only road to the rarest badge and missing a day visibly
costs it.
"""

import os

SENTENCE = (
    "Unlock a rare 'Unbroken' badge only after 30 straight daily "
    "check-ins, and show a streak flame on every profile, so one missed "
    "day visibly costs the badge \u2014 making the daily check-in the "
    "only road to the rarest badge."
)


def _validate(sentence: str) -> None:
    """Enforce the competition gate before writing: UTF-8 text of
    1 to 240 characters, not only white space, exactly one sentence."""
    if not sentence.strip():
        raise SystemExit("entry must not be only white space")
    if not 1 <= len(sentence) <= 240:
        raise SystemExit(
            f"entry is {len(sentence)} characters, outside the 1-240 gate"
        )
    if sentence.strip().count(".") != 1 or not sentence.strip().endswith("."):
        raise SystemExit("entry must be exactly one sentence")


def main() -> None:
    _validate(SENTENCE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        pass  # /output may be a pre-mounted dir we cannot modify
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
