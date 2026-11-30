# Trademark Knockout plugin for Claude

**Live:** https://trademark-knockout.vercel.app

Knockout-search a proposed brand name against the US trademark register, then see how examiners treat names like it.

Trademark Knockout searches live and pending US federal trademarks for marks that could conflict with a proposed name, ranked by how close the mark looks, sounds and reads and how close the goods are, from the USPTO's own bulk files. The plugin adds the knockout workflow a trademark professional runs: search, open the closest records, read how examiners treated comparable applications, and save a report for an attorney. Not legal advice and never a clearance opinion. A free Trademark Knockout account is needed; sign in when Claude asks.

## Commands

- `/trademark-knockout:trademark-search <name> for <what it will be used on>`: Knockout-search a proposed brand name against the US trademark register and save a report for an attorney.

## Skills

- `screen-a-brand-name`: Run a trademark knockout search on a proposed brand name with the Trademark Knockout connector, then read how examiners treat names like it and save a report for an attorney.

## Install

In Claude (web, desktop or mobile): Customize > Plugins, then find it in the directory once it is listed.

In Claude Code:

```
claude plugin marketplace add 2016judea/brick-and-mortar-plugins
claude plugin install trademark-knockout@brick-and-mortar
```

The plugin connects to the Trademark Knockout connector at `https://trademark-knockout.vercel.app/mcp`. It holds no server code and no data:
the skills only say how to use the connector's tools well.

## Support and privacy

Help: [trademark-knockout.vercel.app/support](https://trademark-knockout.vercel.app/support). Privacy: [trademark-knockout.vercel.app/privacy](https://trademark-knockout.vercel.app/privacy).

Independent; not affiliated with the USPTO. Made by Brick and Mortar AI LLC.
