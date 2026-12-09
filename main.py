#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call (Dec 10, 2026).

A deterministic, stdlib-only one-sentence SOL/USD call for tomorrow
(Dec 10, 2026), computed in-session from fresh Dec 9, 2026 market facts.

Fresh facts (Dec 9, 2026, ~15:37 UTC, Finnhub Binance SOL/USDT and
Coinbase):
  * SOL now            $62.76 (Coinbase ~$62.50)
  * Today (Dec 9)      open $58.80, high $63.27, low $58.60, +6.7% on day
  * Dec 8 close        $59.70
  * Dec 7 close        $59.15
  * 7-day range        $55.27-$72.42, midpoint $63.85
  * Catalyst           Fed rate decision TODAY (Dec 9, Powell presser);
                       tomorrow Dec 10 is the reaction day.

Model: the 0.786 Fibonacci retracement of today's $58.80 -> $63.27 rally.
After a +6.7% squeeze into the Fed decision, the sharp call is the
contrarian one: buy-the-rumour longs bank profit into the presser and
the rally gives back almost the whole day, fading to just above the
Dec 8 close. The 0.786 retracement lands at $59.76, a hair above the
Dec 8 close of $59.70, so the two independent anchors agree and the
level is $59.75 (nearest $0.05). The field after a +6.7% day will be
overwhelmingly bullish; a fade to the prior close is the angle it
will not have.
"""

import os
import re

# --- Fresh market data (Dec 9, 2026, ~15:37 UTC) ---------------------------
SPOT = 62.76            # SOL spot, USD (Binance SOL/USDT)
OPEN_TODAY = 58.80      # Dec 9 open
HIGH_TODAY = 63.27      # Dec 9 intraday high
LOW_TODAY = 58.60       # Dec 9 intraday low
CLOSE_DEC8 = 59.70      # Dec 8 close
CLOSE_DEC7 = 59.15      # Dec 7 close
RANGE_7D_LOW = 55.27    # 7-day low
RANGE_7D_HIGH = 72.42   # 7-day high
MID_7D = 63.85          # 7-day midpoint

# --- Fibonacci structure of today's rally -----------------------------------
RALLY = HIGH_TODAY - OPEN_TODAY                    # 4.47
assert abs(RALLY - 4.47) < 1e-9, "rally range is $4.47"
assert LOW_TODAY < OPEN_TODAY < SPOT < HIGH_TODAY, "spot inside today's range"
assert abs((RANGE_7D_LOW + RANGE_7D_HIGH) / 2 - MID_7D) < 0.01, "midpoint checks"
RETRACE_786 = HIGH_TODAY - 0.786 * RALLY          # 59.75658
assert OPEN_TODAY < RETRACE_786 < HIGH_TODAY, "retracement inside the rally"
assert abs(RETRACE_786 - CLOSE_DEC8) < 0.10, "retracement hugs the Dec 8 close"

# --- The call ----------------------------------------------------------------
# Round the 0.786 retracement to the nearest $0.05: a sharp, single number.
POINT = round(RETRACE_786 * 20) / 20
assert POINT == 59.75, "point is $59.75"
assert CLOSE_DEC8 < POINT < SPOT, "fade lands above the prior close, below spot"

ENTRY = (
    f"SOL fades to ${POINT:.2f} on Dec 10 as the Fed-cut rally is sold "
    f"into Powell's presser, with the longs who chased SOL from its "
    f"${OPEN_TODAY:.2f} open to the ${HIGH_TODAY:.2f} high banking profit "
    f"and no fresh bids stepping in above $60."
)

# --- Gates: one sentence, exact level, day, single catalyst ------------------
assert ENTRY.startswith("SOL fades to $59.75 on Dec 10"), "call opens with level+day"
assert "Powell's presser" in ENTRY, "one catalyst named"
assert ENTRY.count("Fed") == 1, "exactly one catalyst mention"
stripped = re.sub(r"\$\d+\.\d+", "PRICE", ENTRY)
assert stripped.count(".") == 1 and stripped.endswith("."), "exactly one sentence"
assert len(ENTRY.split()) <= 45, "tight wording"
assert "$59.75" in ENTRY and "$58.80" in ENTRY and "$63.27" in ENTRY
assert len(ENTRY.split()) == 40, "entry is exactly 40 words"
assert len(ENTRY) == 207, "entry length pinned at 207 chars"

# --- Output -------------------------------------------------------------------
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(
    os.path.abspath(__file__)
)
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
    fh.write(ENTRY + "\n")
print(ENTRY)
