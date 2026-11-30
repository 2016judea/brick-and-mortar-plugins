# Export Classify plugin for Claude

**Live:** https://export-classify.vercel.app

Work an item through the Commerce Control List to candidate ECCNs, then licence needs by destination and party screening.

Export Classify puts the U.S. export control regulations in front of Claude: the Commerce Control List with its deciding paragraphs verbatim, the Country Chart, license exceptions, the U.S. Munitions List and the Consolidated Screening List. The plugin adds the order of review a trade compliance person follows, from jurisdiction to candidate ECCNs read against the item's specs, to licence by destination and screening the buyer. Not legal advice and not a classification determination.

## Commands

- `/export-classify:classify <item and its specs> [to <country>] [buyer <name>]`: Work an item to candidate ECCNs against its specs, then licence needs for a destination and a buyer screen.

## Skills

- `classify-an-export`: Work an item through U.S. export controls with the Export Classify connector, in the regulation's order of review: jurisdiction, candidate ECCNs read against the item's specs, licence by destination, and screening the buyer.

## Install

In Claude (web, desktop or mobile): Customize > Plugins, then find it in the directory once it is listed.

In Claude Code:

```
claude plugin marketplace add 2016judea/brick-and-mortar-plugins
claude plugin install export-classify@brick-and-mortar
```

The plugin connects to the Export Classify connector at `https://export-classify.vercel.app/mcp`. It holds no server code and no data:
the skills only say how to use the connector's tools well.

## Support and privacy

Help: [export-classify.vercel.app/support](https://export-classify.vercel.app/support). Privacy: [export-classify.vercel.app/privacy](https://export-classify.vercel.app/privacy).

Independent; not affiliated with the Bureau of Industry and Security or any government agency. Made by Brick and Mortar AI LLC.
