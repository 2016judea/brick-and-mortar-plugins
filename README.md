# Brick & Mortar plugins for Claude

**Live:** https://brickandmortar.dev

Each plugin pairs one Brick & Mortar connector with skills and commands that tell Claude how to use it well:
the order the tools go in, what a good answer looks like, and what to show the person. The connectors do
the work on our servers. This repository holds only the instructions, never server code or data.

## Install in Claude Code

```
claude plugin marketplace add 2016judea/brick-and-mortar-plugins
claude plugin install <plugin>@brick-and-mortar
```

In Claude (web, desktop or mobile), each plugin is listed in the directory under Customize > Plugins.

| Plugin | What it does | Install name |
|---|---|---|
| [Substack in Print](plugins/substack-in-print) | Turn a Substack into a printed magazine with a public-domain artist in residence. | `substack-in-print@brick-and-mortar` |
| [Appeal the Denial](plugins/appeal-the-denial) | Read a health insurance denial and get every appeal deadline and a draft appeal letter. | `appeal-the-denial@brick-and-mortar` |
| [Trademark Knockout](plugins/trademark-knockout) | Knockout-search a proposed brand name against the US trademark register, then see how examiners treat names like it. | `trademark-knockout@brick-and-mortar` |
| [Trading Harness](plugins/trading-harness) | Value a company from its SEC filings and check your own broker exports, with every number calculated, never guessed. | `trading-harness@brick-and-mortar` |
| [Travel Intelligence](plugins/travel-intelligence) | For travel advisors: research a destination for a client brief, compare hotels, and check an itinerary actually works. | `travel-intelligence@brick-and-mortar` |
| [Fair Line](https://github.com/2016judea/fair-line-plugin) | Is this NFL line worth it, and is this trend real or noise. Skills plus the Fair Line connector. | `fair-line@brick-and-mortar` |

Help: aidan@brickandmortar.dev, or each product's own support page linked from its plugin README.

Copyright Brick and Mortar AI LLC. All rights reserved; see LICENSE.
