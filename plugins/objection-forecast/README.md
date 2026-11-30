# Objection Forecast plugin for Claude

**Live:** https://objection-forecast.vercel.app

See the objections state reviewers raised on insurance filings like yours, and turn them into a pre-filing checklist.

Objection Forecast reads past insurance rate, rule and form filings and the objection letters state reviewers sent on them, from public SERFF Filing Access records (personal auto in Texas and California today). The plugin adds the pre-filing review: forecast the objection topics, read the closest past filings, turn the asks into a checklist, then check the reviewer and the timeline. Not legal or actuarial advice.

## Commands

- `/objection-forecast:forecast-objections <state, filing type, product and what the filing does>`: See what state reviewers objected to on filings like your draft, and get a pre-filing checklist of their asks.

## Skills

- `prepare-a-rate-filing`: Review a draft insurance rate, rule or form filing with the Objection Forecast connector before it goes to the department, and turn past objection letters into a pre-filing checklist.

## Install

In Claude (web, desktop or mobile): Customize > Plugins, then find it in the directory once it is listed.

In Claude Code:

```
claude plugin marketplace add 2016judea/brick-and-mortar-plugins
claude plugin install objection-forecast@brick-and-mortar
```

The plugin connects to the Objection Forecast connector at `https://objection-forecast.vercel.app/mcp`. It holds no server code and no data:
the skills only say how to use the connector's tools well.

## Support and privacy

Help: [objection-forecast.vercel.app/support](https://objection-forecast.vercel.app/support). Privacy: [objection-forecast.vercel.app/privacy](https://objection-forecast.vercel.app/privacy).

Independent; not affiliated with SERFF, the NAIC or any state department of insurance. Made by Brick and Mortar AI LLC.
