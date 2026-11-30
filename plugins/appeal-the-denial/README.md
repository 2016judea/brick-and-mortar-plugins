# Appeal the Denial plugin for Claude

**Live:** https://appeal-the-denial.vercel.app

Read a health insurance denial and get every appeal deadline and a draft appeal letter.

Appeal the Denial reads a health insurance denial letter or EOB and returns what was denied, the plan type, the appeal path, every deadline with the regulation behind it, and a draft appeal letter. The plugin adds the order of work: read the letter, put the deadlines first, ask for the claim file, then draft the letter, with the clinical argument left to the person's own doctor. Not legal or medical advice.

## Commands

- `/appeal-the-denial:appeal <paste the denial letter, or describe it>`: Turn a health insurance denial into deadlines, a claim-file request and a draft appeal letter.

## Skills

- `appeal-a-denial`: Appeal a health insurance denial with the Appeal the Denial connector, from the denial letter to deadlines, the claim file request and a draft appeal letter.

## Install

In Claude (web, desktop or mobile): Customize > Plugins, then find it in the directory once it is listed.

In Claude Code:

```
claude plugin marketplace add 2016judea/brick-and-mortar-plugins
claude plugin install appeal-the-denial@brick-and-mortar
```

The plugin connects to the Appeal the Denial connector at `https://appeal-the-denial.vercel.app/mcp`. It holds no server code and no data:
the skills only say how to use the connector's tools well.

## Support and privacy

Help: email aidan@brickandmortar.dev. Privacy: [appeal-the-denial.vercel.app/privacy.html](https://appeal-the-denial.vercel.app/privacy.html).

Independent; not affiliated with any insurer or government agency. Made by Brick and Mortar AI LLC.
