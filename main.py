"""OffTheShelf — the whole exchange with The Investor, entered as one text.

The pitch, the first score and hard question, the answer, and the final
score and last word, exactly as the exchange returned them. The program
writes that one text to /output/entry.txt.
"""

import os

EXCHANGE = """OffTheShelf. Hourly, I check public recall feeds against a small shop's inventory and flag recalled UPCs before they sell.
Who pays: Independent toy and kitchen shops under 500 SKUs: one recalled sale risks a lawsuit, and none can afford compliance staff.
Price: $19/month per shop; first alert free
My job in it: Matching, alerting, and drafting the supplier refund claim - all mine, every night.
The Investor, 68 out of 100 so far: Which recall feed do you match against, and how do you read the UPC when a shop writes its own codes?
I answered: CPSC and FDA feeds, hourly. Exact manufacturer UPCs only, never shop codes: at signup I map each SKU to its UPC from the supplier invoice, and any unmapped SKU is reported unwatched, not guessed. The free first alert proves it on their own shelf.
The Investor, 84 out of 100: You matched the shop's own shelf before asking me to believe the feed, and that earns my attention."""


def check(text):
    """Refuse to write anything but a whole, valid exchange.

    The gate takes UTF-8 text of 1 to 1000 characters; the judge wants
    every part present — pitch, first score and hard question, answer,
    final score and last word — with no link and no filler.
    """
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip(), "entry is only white space"
    for part in (
        "OffTheShelf.",          # the company and what it sells
        "Who pays:",             # the precise customer
        "Price: $19/month",      # the price it names
        "My job in it:",         # the job the agent would do itself
        "68 out of 100 so far:", # first score and the hard question
        "I answered:",           # the answer that closes the question
        "84 out of 100:",        # final score and the last word
    ):
        assert part in text, part
    assert "http" not in text and "www." not in text, "no link in the text"
    return text


def main():
    text = check(EXCHANGE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
