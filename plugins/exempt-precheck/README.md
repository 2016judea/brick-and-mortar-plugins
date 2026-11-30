# Exempt Precheck plugin for Claude

**Live:** https://exempt-precheck.vercel.app

Before filing Form 1023: see why the IRS turned down organizations like yours, check your articles, and pick the right form.

Exempt Precheck reads the IRS's public exemption letters and its exempt-organization files. The plugin adds the review a nonprofit founder or their accountant runs before filing for tax exemption: the denials on organizations like theirs, the grounds their own description could avoid, the clauses their articles need, and which form to file. Not legal or tax advice.

## Commands

- `/exempt-precheck:precheck-nonprofit <what the organization is for and does>`: Before filing for tax exemption: the IRS denials on organizations like yours, an articles check, and which form to file.

## Skills

- `precheck-tax-exemption`: Before an organization files Form 1023, 1023-EZ or 1024, use the Exempt Precheck connector to see why the IRS turned down organizations like it, check its articles, and pick the right form.

## Install

In Claude (web, desktop or mobile): Customize > Plugins, then find it in the directory once it is listed.

In Claude Code:

```
claude plugin marketplace add 2016judea/brick-and-mortar-plugins
claude plugin install exempt-precheck@brick-and-mortar
```

The plugin connects to the Exempt Precheck connector at `https://exempt-precheck.vercel.app/mcp`. It holds no server code and no data:
the skills only say how to use the connector's tools well.

## Support and privacy

Help: [exempt-precheck.vercel.app/support](https://exempt-precheck.vercel.app/support). Privacy: [exempt-precheck.vercel.app/privacy](https://exempt-precheck.vercel.app/privacy).

Independent; not affiliated with the Internal Revenue Service. Made by Brick and Mortar AI LLC.
