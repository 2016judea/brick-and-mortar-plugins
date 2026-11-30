# Predicate Finder plugin for Claude

**Live:** https://predicatefinder.vercel.app

Find the FDA product code and candidate 510(k) predicates for a new medical device, with their summaries and recalls.

Predicate Finder is the public-record research a regulatory affairs person does before a 510(k): the product code a device falls in, the cleared devices that are candidate predicates, what their 510(k) summaries say, their predicate lineage and their recalls. The plugin adds the order a regulatory professional works in and the bar for a predicate shortlist. Research from the public record, not regulatory advice.

## Commands

- `/predicate-finder:find-predicate <device, its intended use and technology>`: From a device description to the FDA product code and a read, recall-checked shortlist of 510(k) predicates.

## Skills

- `find-a-predicate`: Research a 510(k) with the Predicate Finder connector, from the FDA product code to a shortlist of candidate predicates with their summaries, lineage and recalls.

## Install

In Claude (web, desktop or mobile): Customize > Plugins, then find it in the directory once it is listed.

In Claude Code:

```
claude plugin marketplace add 2016judea/brick-and-mortar-plugins
claude plugin install predicate-finder@brick-and-mortar
```

The plugin connects to the Predicate Finder connector at `https://predicatefinder.vercel.app/mcp`. It holds no server code and no data:
the skills only say how to use the connector's tools well.

## Support and privacy

Help: [predicatefinder.vercel.app/support](https://predicatefinder.vercel.app/support). Privacy: [predicatefinder.vercel.app/privacy](https://predicatefinder.vercel.app/privacy).

Independent; not affiliated with or endorsed by the U.S. Food and Drug Administration. Made by Brick and Mortar AI LLC.
