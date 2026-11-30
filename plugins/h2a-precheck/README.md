# H-2A Precheck plugin for Claude

**Live:** https://h2a-precheck.vercel.app

Check a draft H-2A job order term by term against the rules, the AEWR and past orders before it is filed.

H-2A Precheck checks a draft H-2A job order from public records: each required term against 20 CFR 655 subpart B and the state's adverse effect wage rate, the most similar past orders and what happened to them, and the appeal decisions on denials that turned on the same terms. The plugin adds the loop that makes the check complete: fill every needs_info term, re-run, and finish with the filing dates. Not legal advice.

## Commands

- `/h2a-precheck:check-job-order <paste the draft job order or its key terms>`: Check a draft H-2A job order against the rules and the AEWR, close the gaps, and get the filing dates.

## Skills

- `precheck-a-job-order`: Check a draft H-2A job order term by term with the H-2A Precheck connector, close every needs_info item, and finish with past orders, decisions and filing dates.

## Install

In Claude (web, desktop or mobile): Customize > Plugins, then find it in the directory once it is listed.

In Claude Code:

```
claude plugin marketplace add 2016judea/brick-and-mortar-plugins
claude plugin install h2a-precheck@brick-and-mortar
```

The plugin connects to the H-2A Precheck connector at `https://h2a-precheck.vercel.app/mcp`. It holds no server code and no data:
the skills only say how to use the connector's tools well.

## Support and privacy

Help: [h2a-precheck.vercel.app/support](https://h2a-precheck.vercel.app/support). Privacy: [h2a-precheck.vercel.app/privacy](https://h2a-precheck.vercel.app/privacy).

Independent; not affiliated with the U.S. Department of Labor. Made by Brick and Mortar AI LLC.
