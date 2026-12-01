---
name: review-my-trades
description: Review a person's own broker exports with the Trading Harness connector: realized P&L, stop coverage, wash sales and a rebalance list. Use when someone pastes or attaches a transactions, positions or orders CSV and asks "how did I do", "what's my win rate", "am I covered by stops", "did I trigger a wash sale", or "what do I buy and sell to hit my targets".
---

# Review my trades

All of this is arithmetic on the files the person brings. The tools read E*TRADE downloads and plain columns (date, action, symbol, quantity, price, fee).

**Not professional tax or investment advice.** The wash-sale and realized P&L results are calculations on the person's own exports, not a ruling on their tax position. Each answer that touches tax says so in one line and points to a qualified tax professional for anything they file.

## The sequence

1. **Get the files.** Transactions CSV for P&L and wash sales; positions CSV plus orders CSV for stop coverage; positions CSV plus target weights for a rebalance. In Claude Code, read them from disk and pass the text.
2. **Results.** `realized_pnl`: win rate, net, average win and loss, payoff ratio, holding period.
3. **Risk.** `stop_coverage_check` with positions and orders (and their size cap and cash if they give them).
4. **Tax.** `wash_sale_check` on the transactions.
5. **Rebalance.** `rebalance_order_list` with positions and target weights.

## How to present it

- Results first: net, win rate, payoff ratio, in one line.
- Every flag from the stop check, worst first. An UNCHECKED row is not a passing row: say why it could not be checked.
- Say which columns each result used and which rows it set aside.
- A rebalance list is arithmetic, not an order. The person places any trade themselves at their broker.
- A wash-sale result carries the line: "This is a calculation on your export, not tax advice; a tax professional can confirm it for your return."

## Limits

- Trading Harness has no broker connection: it places, previews and stages no orders.
- Figures are reported exactly as the tools return them.
