# Bid Basis plugin for Claude

**Live:** https://bid-basis.vercel.app

Check a construction estimate against prevailing wages, producer price indexes and tariffs, with a cited backup sheet.

Bid Basis is the public-record layer under a construction estimate: Davis-Bacon prevailing wages, BLS market wages, BLS producer price indexes for materials, and Section 232 tariff actions. The plugin adds an estimator's review: check every line, drill into each flag, escalate stale prices, then write a backup sheet where every number carries its record. A free Bid Basis account is needed; sign in when Claude asks.

## Commands

- `/bid-basis:check-estimate <paste the estimate lines or attach the file>`: Check estimate lines against prevailing wages, material price indexes and unit math, then write a cited backup sheet.
- `/bid-basis:prevailing-wage <trade> in <county>, <state> [Building|Residential|Heavy|Highway]`: Look up the Davis-Bacon prevailing wage for a trade in a county, with the wage determination behind it.

## Skills

- `check-an-estimate`: Review a construction estimate against the public record with the Bid Basis connector, then write a cited backup sheet.

## Install

In Claude (web, desktop or mobile): Customize > Plugins, then find it in the directory once it is listed.

In Claude Code:

```
claude plugin marketplace add 2016judea/brick-and-mortar-plugins
claude plugin install bid-basis@brick-and-mortar
```

The plugin connects to the Bid Basis connector at `https://bid-basis.vercel.app/mcp`. It holds no server code and no data:
the skills only say how to use the connector's tools well.

## Support and privacy

Help: [bid-basis.vercel.app/support](https://bid-basis.vercel.app/support). Privacy: [bid-basis.vercel.app/privacy](https://bid-basis.vercel.app/privacy).

Independent; not affiliated with the U.S. Department of Labor or the Bureau of Labor Statistics. Made by Brick and Mortar AI LLC.
