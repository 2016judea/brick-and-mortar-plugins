# Trading Harness plugin for Claude

**Live:** https://trading-harness-mcp.vercel.app

Value a company from its SEC filings and check your own broker exports, with every number calculated, never guessed.

Trading Harness calculates and never trades: owner-earnings valuation and the reverse DCF from a company's SEC filings, and arithmetic on the person's own broker exports (realized P&L, stop coverage, rebalancing, wash sales). The plugin adds the valuation sequence that keeps a single verdict honest and the order for reviewing a book.

**Not professional tax or investment advice.** Trading Harness does arithmetic on public filings and on the files you bring. Its wash-sale, realized P&L and rebalance results are calculations, not tax, legal or investment advice; check anything you file or trade on with a qualified tax professional or adviser.

## Commands

- `/trading-harness:review-trades <attach or paste transactions / positions / orders CSVs>`: Review your broker exports: realized P&L, stop coverage, wash sales, and a rebalance list.
- `/trading-harness:value <ticker> <share price>`: Value a company from its SEC filings at today's price: owner earnings, the growth the price requires, and a benchmark.

## Skills

- `review-my-trades`: Review a person's own broker exports with the Trading Harness connector: realized P&L, stop coverage, wash sales and a rebalance list.
- `value-a-stock`: Value a public company from its SEC filings with the Trading Harness connector, using owner earnings, the reverse DCF and a benchmark business so one verdict can't mislead.

## Install

In Claude (web, desktop or mobile): Customize > Plugins, then find it in the directory once it is listed.

In Claude Code:

```
claude plugin marketplace add 2016judea/brick-and-mortar-plugins
claude plugin install trading-harness@brick-and-mortar
```

The plugin connects to the Trading Harness connector at `https://trading-harness-mcp.vercel.app/mcp`. It holds no server code and no data:
the skills only say how to use the connector's tools well.

## Support and privacy

Help: email aidan@brickandmortar.dev. Privacy: [trading-harness-mcp.vercel.app/privacy](https://trading-harness-mcp.vercel.app/privacy).

Independent; not affiliated with the SEC or any broker. Made by Brick and Mortar AI LLC.
