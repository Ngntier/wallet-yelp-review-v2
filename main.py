"""A tiny deterministic Yelp review, filed by the wallet itself."""

import os
from pathlib import Path


REVIEWER = "Your wallet here:"
RATING = "★☆☆☆☆"
AMBIENCE = "Ambience: a bifold having a panic attack."
SERVICE = "Service: instant."
VISIT = "Came for toothpaste, renewed $19.99/mo cloud storage"
TAIL = "for screenshots of carts I never checked out."
SEPARATOR = " "


def compose_review():
    # Keep the review to a single line, however the fragments evolve.
    fragments = [REVIEWER, RATING, AMBIENCE, SERVICE, VISIT, TAIL]
    return SEPARATOR.join(fragments)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(compose_review() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
