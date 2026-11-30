# Label Precheck plugin for Claude

**Live:** https://label-precheck.vercel.app

Check an alcohol label's text against the TTB rules and see approved labels like it before you file for a COLA.

Label Precheck checks a US alcohol beverage label's text and fields against 27 CFR parts 4, 5, 7 and 16, with the regulation's own words and citation on every finding, and shows labels TTB has already approved. The plugin adds the review a compliance person runs before filing: what must be fixed, kept apart from what a person has to check on the artwork, then approved labels worded like it. Not legal advice.

## Commands

- `/label-precheck:check-label <paste the label text or attach the artwork>`: Check an alcohol label's text against the TTB rules and show approved labels like it, before filing for a COLA.

## Skills

- `precheck-a-label`: Check an alcohol beverage label against the TTB rules with the Label Precheck connector before filing for a COLA, and find approved labels worded like it.

## Install

In Claude (web, desktop or mobile): Customize > Plugins, then find it in the directory once it is listed.

In Claude Code:

```
claude plugin marketplace add 2016judea/brick-and-mortar-plugins
claude plugin install label-precheck@brick-and-mortar
```

The plugin connects to the Label Precheck connector at `https://label-precheck.vercel.app/mcp`. It holds no server code and no data:
the skills only say how to use the connector's tools well.

## Support and privacy

Help: [label-precheck.vercel.app/support](https://label-precheck.vercel.app/support). Privacy: [label-precheck.vercel.app/privacy](https://label-precheck.vercel.app/privacy).

Independent; not affiliated with the Alcohol and Tobacco Tax and Trade Bureau. Made by Brick and Mortar AI LLC.
