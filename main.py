#!/usr/bin/env python3
"""make.fun entry: Sell a Comb to a Bald Man in One Line.

Writes one line to /output/entry.txt: a one-line pitch selling a comb to a bald man.
"""

TEXT = "This comb \u2014 yours for $2 \u2014 won't grow hair, but it will part the wind like a gentleman and keep your shine perfectly groomed."


def main() -> None:
    import os

    assert 1 <= len(TEXT) <= 199, "entry must be 1-199 characters"
    assert TEXT.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
