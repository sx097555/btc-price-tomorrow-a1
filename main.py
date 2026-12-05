#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason - make.fun entry.

Writes one exact BTC price call plus one sentence of reasoning to
/output/entry.txt (gate: 1-280 chars of UTF-8 text).

Market context (checked 2026-12-06 ~00:20 CST, before writing):
- BTC crashed from ~$59,000 (Dec 2 close $58,935) to a Dec 4 close of
  $45,500 (-13.9% that day), then printed a Dec 5 intraday low of
  $40,833 and was trading around $42,500 late on Dec 5.
- Target: Binance BTC/USDT daily close at 00:00 UTC on 2026-12-07
  (the close of the Dec 6 daily candle).

Three candidates, compared on specificity, credibility and anchors:
- A) $44,850 - dead-cat bounce toward the $45,500 Dec 4 close.
  Needs a +5.5% recovery day; a hopeful tail call.
- B) $41,300 - the slide continues past the $40,833 low, pinned just
  above the $40,000 line, with Trump Media's $25M margin call keeping
  forced selling alive. Needs a third straight red day after -30%
  in two days; a fearful tail call.
- C) $43,200 - sellers exhaust into the $42,000 shelf and dip buyers
  lift BTC off the low, but the bounce stalls below the $45,500 Dec 4
  close. CHOSEN: four concrete price anchors, closest to the current
  ~$42,500 (the highest-probability zone), neither a heroic bounce
  nor continued panic; the reason names the level, the flow and the
  pattern.

Revision note: the entry text itself is unchanged from the first
draft; this revision adds a structural guard - the program now
verifies the entry contains exactly one "$"-prefixed price (a range,
a band or several prices would not be a call) before writing it.
"""

import os
import re

ENTRY = (
    "$43,200 \u2014 after the two-day washout from $59,000 to the "
    "$40,833 low, sellers exhaust into the $42,000 shelf and dip "
    "buyers lift BTC off the low, but the bounce stalls below the "
    "$45,500 Dec 4 close."
)

# The call itself is the first price; the other figures are the
# reasoning's anchors (the washout low, the shelf, the prior close).
# Guard: the entry must open with exactly one call price and must not
# present a range or a second call.
PRICE_RE = re.compile(r"\$\d{1,3}(?:,\d{3})+(?:\.\d+)?")


def main() -> None:
    # Competition gate: /output/entry.txt must be 1-280 chars of UTF-8
    # text, exactly one price and one sentence of reasoning.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, must be 1-280"
    assert ENTRY.startswith("$43,200"), "entry must open with the single call price"
    assert len(PRICE_RE.findall(ENTRY.split("\u2014", 1)[0])) == 1, (
        "call must be a single exact price, not a range"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} chars)")
    print(ENTRY)


if __name__ == "__main__":
    main()
