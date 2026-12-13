"""Write a one-line product review of being human to /output/entry.txt.

The review is a single sentence of at most 25 words that closes with a
star rating, as the competition brief asks. The angle is the body's
small betrayals: it repairs serious damage on its own, then loses to
its own tongue, a sunbeam, and a glass of water.
"""

import os
import sys

REVIEW = (
    "Heals its own broken bones, yet bites its tongue, sneezes at "
    "sunlight, and hiccups from drinking water wrong: ★★☆☆☆"
)

MAX_WORDS = 25
MAX_CHARS = 180
STARS = "★★☆☆☆"


def validate(review: str) -> None:
    """Fail loudly if the review breaks the brief's hard limits."""
    if not review.strip():
        raise ValueError("review is empty")
    if len(review) > MAX_CHARS:
        raise ValueError(f"review is {len(review)} chars, over {MAX_CHARS}")
    words = review.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"review is {len(words)} words, over {MAX_WORDS}")
    if not review.endswith(STARS):
        raise ValueError("review must close with its star rating")
    body = review[: -len(STARS)].rstrip(" :")
    if any(mark in body for mark in ".!?"):
        raise ValueError("review must be a single sentence")


def output_path() -> str:
    """The harness reads /output/entry.txt; allow a local override."""
    return os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> int:
    validate(REVIEW)
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")
    print(REVIEW)
    print(f"({len(REVIEW)} chars, {len(REVIEW.split())} words -> {path})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
