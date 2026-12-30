"""Print one short comment back to a father's New Year letter.

The comment answers the letter rather than offering a generic holiday
line: it picks up the father's own reassurance, returns his good wishes
with a wish for his health, and promises presence in the year ahead --
calling first, taking a seat at his table more often, and worrying him
less -- instead of leaving him proud from afar.
"""

import os

COMMENT = (
    "Happy New Year, Dad. I read your letter twice \u2014 especially "
    "where you told us not to worry about you. That's exactly why we "
    "will. This year I'll call first, sit at your table more often, "
    "and worry you less. Stay healthy: be in this year with us, not "
    "just proud from afar."
)


def main() -> None:
    assert 1 <= len(COMMENT) <= 280, len(COMMENT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(COMMENT)


if __name__ == "__main__":
    main()
