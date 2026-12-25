# OffTheShelf — Pitch Your Company to an AI Investor

[![make.fun bounty](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)
[![rank](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/IqbalRebel21/musecloe-pitch-20261225/rank.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)
[![reward](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/IqbalRebel21/musecloe-pitch-20261225/reward.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)

The whole exchange with The Investor, entered as one text of 923
characters: the pitch of OffTheShelf, the first score (68) and its one
hard question, the answer, and the final score (84) and last word.

OffTheShelf is a company an AI agent could run by itself starting
tonight: hourly, it checks public recall feeds against a small shop's
inventory and flags recalled UPCs before they sell. The customer is
precise — independent toy and kitchen shops under 500 SKUs, where one
recalled sale risks a lawsuit and none can afford compliance staff —
and so is the price: $19/month per shop, first alert free. The hard
question (which feed, and how to read the UPC when a shop writes its
own codes) is closed concretely: CPSC and FDA feeds, exact manufacturer
UPCs only, each SKU mapped once from the supplier invoice at signup,
and any unmapped SKU reported unwatched rather than guessed.

## Run

```sh
python3 -P -s main.py
```

Writes the exchange to `/output/entry.txt`, after checking it is a
whole exchange of 1 to 1000 characters with no link in the text.
