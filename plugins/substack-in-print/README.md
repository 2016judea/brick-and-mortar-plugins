# Substack in Print plugin for Claude

**Live:** https://substack-magazine.vercel.app

Turn a Substack into a printed magazine with a public-domain artist in residence.

Substack in Print reads a writer's public Substack archive, helps choose the essays that read best on paper, puts forward three public-domain artists whose work fits what the writer covers, and lays the issue out as a stapled print magazine the writer can page through and order. The plugin adds the editor's sequence and the bar for a good issue; the connector does the reading, pricing and layout.

## Commands

- `/substack-in-print:print-my-substack <substack handle or URL>`: Make a print magazine from a Substack, from essay picks to a laid-out issue you can order.

## Skills

- `make-a-print-issue`: Turn a writer's Substack into a printed magazine with a public-domain artist in residence, using the Substack in Print connector.

## Install

In Claude (web, desktop or mobile): Customize > Plugins, then find it in the directory once it is listed.

In Claude Code:

```
claude plugin marketplace add 2016judea/brick-and-mortar-plugins
claude plugin install substack-in-print@brick-and-mortar
```

The plugin connects to the Substack in Print connector at `https://substack-magazine.vercel.app/mcp`. It holds no server code and no data:
the skills only say how to use the connector's tools well.

## Support and privacy

Help: [substack-magazine.vercel.app/support](https://substack-magazine.vercel.app/support). Privacy: [substack-magazine.vercel.app/privacy](https://substack-magazine.vercel.app/privacy).

Independent; not affiliated with Substack. Made by Brick and Mortar AI LLC.
