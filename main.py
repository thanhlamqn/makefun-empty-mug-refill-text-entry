"""Write the empty mug's 3 PM refill text to /output/entry.txt.

The mug texts like a co-conspirator with a plan: it is empty, its
owner is buffering, the kettle just freed up, and one refill gets
them both into the 4 PM meeting looking dangerously competent.
Clean, specific, one beat: empty mug, buffering owner, free kettle.
"""

import os

TEXT = (
    "3pm. I'm empty, you're buffering, and the kettle just freed up. "
    "Refill me now and we walk into that 4pm meeting looking "
    "dangerously competent."
)
LIMIT = 159


def main():
    assert 1 <= len(TEXT) <= LIMIT, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
