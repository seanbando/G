# Fact-check: The GameStop Candle (Jan 28, 2021)

Prices are pre-split (GameStop did a 4-for-1 split in July 2022). On screen: small "Jan 28, 2021, before the split".

| Claim | Check | Status |
|---|---|---|
| Robinhood blocked GameStop that day | Robinhood (and TD Ameritrade, Interactive Brokers, Webull) restricted purchases of GME, AMC and others on Jan 28, 2021; selling was still allowed. Script says "blocked GameStop"; it blocked buying (selling was allowed), which the frame-1 BUY button shows. | VERIFIED (AP, CBC, TechCrunch) |
| Shot up to $483 | Intraday high $483. | VERIFIED (multiple outlets) |
| Closed at $193 | Close $193.60, down 44% on the day (prior close $347.51). | VERIFIED (AP, Fox Business) |
| Crashed by more than half | From the $483 high to the intraday low. Reported lows differ ($112.25 in exchange data, $115 and $131 in news reports); every version is a drop of over 70% from the high, so "more than half" holds. Script avoids an exact low. | VERIFIED (safe wording) |
| Red because it closed lower than it opened | Open was $265 in exchange data (some reports say ~$350); both are above the $193.60 close, so the candle is red either way. Script avoids an exact open. | VERIFIED |
| Wick top = high, wick bottom = low, body = open to close, green = closed higher | Standard candlestick definitions. | OK |
| Long wick = a fight, and whoever pushed the price back won | Standard beginner reading (upper wick = sellers pushed price back down from the high). Hedged as an interpretation. | OK |

Rules check: hook in ~3 s with a real name; juiciest fact (483 -> crash -> 193) in seconds 3-8; no sentence starts with a number or year; spoken send line; no "save this".

## Outside review (GPT), applied
- Close is $193.60, not $193: script now says "$193.60".
- Open $265, high $483, low $112.25 confirmed (StocksPriceHistory.com), so "crashed by more than half" holds.
- Wick/body/colour explanation confirmed (Charles Schwab, "How to read stock charts").
- "Whoever pushed the price back won" was interpretation; changed to "the price hit an extreme, then got pushed back before the close" (no claim of lasting control).
- On-screen chart must use unadjusted pre-split prices to match the spoken numbers.

## Full-explanation pass
- Added "every candle is one stretch of time: a day, an hour, even a minute" (standard: each candle covers one chart period).
- Added the low, $112.25 (confirmed by the outside review, StocksPriceHistory.com).
- Body: red = opened at the top, closed at the bottom; green = opened at the bottom, closed at the top (Charles Schwab, "How to read stock charts"). Open $265 is above the $193.60 close, so the red reading matches this candle.
- Send line and question removed at the user's request.
