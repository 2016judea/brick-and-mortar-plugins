---
name: value-a-stock
description: Value a public company from its SEC filings with the Trading Harness connector, using owner earnings, the reverse DCF and a benchmark business so one verdict can't mislead. Use when someone asks "is X undervalued", "what growth is priced into X", "value X at $price", "which of these is cheapest", or "is X a buy".
---

# Value a stock

A single fair-value number moves with the hurdle rate. The reading that holds up is the comparison: what growth the price asks for, against what the business has already delivered, next to a business everyone agrees is good.

## The sequence

1. **Price and date.** The tools have no price feed. Get the current share price from the person, or one you can cite, and say what date it is from.
2. **The record.** `as_reported_financials` for the last several years, exactly as filed. Point out anything unusual (a loss year, a big write-down, share count moving).
3. **Owner earnings.** `owner_earnings_valuation` with the price. If the result has `refused` set, that is the answer: its reason is reported and the valuation ends there, with no value worked out by hand.
4. **What the price requires.** `growth_priced_into_stock`: the reverse DCF at several required returns. This reading does not depend on the hurdle.
5. **Against a benchmark.** `compare_valuations` with the company and one or two businesses Berkshire Hathaway owns in a comparable line (for example KO, AXP, AAPL), with their prices. At a 10% hurdle against a 5%+ long bond, the model reads most businesses as overvalued, Coca-Cola included; the gap against the benchmark is what tells you something.

## How to present it

- First line: the expectations gap (growth the price requires minus growth delivered) and how it compares with the benchmark.
- Then owner-earnings yield against the long bond with its date, and the value anchors per share.
- Every number exactly as returned.
- A line that this is not professional investment or tax advice, whenever the person is deciding a trade.

## Limits

- Every number comes from a tool result; none is estimated or rounded into a new figure.
- Trading Harness has no broker connection: it places, previews and stages no orders.
