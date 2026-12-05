#!/usr/bin/env python3
"""A one-line sales pitch for a comb, aimed at a bald customer.

The joke premise: selling a comb to a man with no hair sounds impossible,
so the pitch leans into the absurdity instead of pretending otherwise.
It admits up front that the comb won't grow hair — honesty is the hook.

Rather than promising regrowth, it sells what a comb can still honestly
do: part the wind like a gentleman and keep the shine perfectly groomed.
The humour comes from treating a shiny bald head as something worth
grooming, turning a useless product into a charming, self-aware offer.
The two-dollar price keeps the joke grounded: a bargain for a comb
nobody needs, sold with a straight face and a wink.
Two dollars is also the whole point of the deal — cheap enough that
buying it feels like a joke you tell with your wallet, not a purchase
you have to justify to anyone.
"""

import os

# The pitch line: honest about the comb's limits, confident about the shine.
TEXT = "This comb \u2014 yours for $2 \u2014 won't grow hair, but it will part the wind like a gentleman and keep your shine perfectly groomed."


def main():
    assert 1 <= len(TEXT) <= 199
    assert TEXT.strip()
    os.makedirs("/output", exist_ok=True)
    # Write the single pitch line exactly as written, in UTF-8.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
