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
| [Bid Basis](plugins/bid-basis) | Check a construction estimate against prevailing wages, producer price indexes and tariffs, with a cited backup sheet. | `bid-basis@brick-and-mortar` |
| [Trademark Knockout](plugins/trademark-knockout) | Knockout-search a proposed brand name against the US trademark register, then see how examiners treat names like it. | `trademark-knockout@brick-and-mortar` |
| [Predicate Finder](plugins/predicate-finder) | Find the FDA product code and candidate 510(k) predicates for a new medical device, with their summaries and recalls. | `predicate-finder@brick-and-mortar` |
| [Export Classify](plugins/export-classify) | Work an item through the Commerce Control List to candidate ECCNs, then licence needs by destination and party screening. | `export-classify@brick-and-mortar` |
| [H-2A Precheck](plugins/h2a-precheck) | Check a draft H-2A job order term by term against the rules, the AEWR and past orders before it is filed. | `h2a-precheck@brick-and-mortar` |
| [Label Precheck](plugins/label-precheck) | Check an alcohol label's text against the TTB rules and see approved labels like it before you file for a COLA. | `label-precheck@brick-and-mortar` |
| [Objection Forecast](plugins/objection-forecast) | See the objections state reviewers raised on insurance filings like yours, and turn them into a pre-filing checklist. | `objection-forecast@brick-and-mortar` |
| [Criteria Check](plugins/criteria-check) | Walk an EB-1A or NIW case criterion by criterion against how the AAO ruled on evidence like it. | `criteria-check@brick-and-mortar` |
| [Radio Precheck](plugins/radio-precheck) | Turn a radio device's specs into an FCC compliance plan: rules, tests, authorization route, RF exposure, labels and similar grants. | `radio-precheck@brick-and-mortar` |
| [Trading Harness](plugins/trading-harness) | Value a company from its SEC filings and check your own broker exports, with every number calculated, never guessed. | `trading-harness@brick-and-mortar` |
| [Exempt Precheck](plugins/exempt-precheck) | Before filing Form 1023: see why the IRS turned down organizations like yours, check your articles, and pick the right form. | `exempt-precheck@brick-and-mortar` |
| [Travel Intelligence](plugins/travel-intelligence) | For travel advisors: research a destination for a client brief, compare hotels, and check an itinerary actually works. | `travel-intelligence@brick-and-mortar` |
| [Comment Letter Check](plugins/comment-letter-check) | Check a draft disclosure against the SEC staff comments issued on disclosures like it, before you file. | `comment-letter-check@brick-and-mortar` |
| [Fair Line](https://github.com/2016judea/fair-line-plugin) | Is this NFL line worth it, and is this trend real or noise. Skills plus the Fair Line connector. | `fair-line@brick-and-mortar` |

Help: aidan@brickandmortar.dev, or each product's own support page linked from its plugin README.

Copyright Brick and Mortar AI LLC. All rights reserved; see LICENSE.
