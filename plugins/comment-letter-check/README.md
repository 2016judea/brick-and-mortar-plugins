# Comment Letter Check plugin for Claude

**Live:** https://comment-letter-check.vercel.app

Check a draft disclosure against the SEC staff comments issued on disclosures like it, before you file.

Comment Letter Check reads the SEC Division of Corporation Finance's public comment letters and the company responses, split into numbered comments with the company's answer to each. The plugin adds the pre-filing review a securities lawyer or reporting team runs: find the comments on similar disclosures, turn them into a checklist, and see how companies answered. Not legal or accounting advice.

## Commands

- `/comment-letter-check:sec-precheck <paste the draft disclosure> [form] [industry]`: Check a draft disclosure against SEC staff comments on similar disclosures, as a checklist with how companies answered.

## Skills

- `prefile-a-disclosure`: Check a draft SEC disclosure against the staff comments issued on disclosures like it, with the Comment Letter Check connector, and turn them into a pre-filing checklist.

## Install

In Claude (web, desktop or mobile): Customize > Plugins, then find it in the directory once it is listed.

In Claude Code:

```
claude plugin marketplace add 2016judea/brick-and-mortar-plugins
claude plugin install comment-letter-check@brick-and-mortar
```

The plugin connects to the Comment Letter Check connector at `https://comment-letter-check.vercel.app/mcp`. It holds no server code and no data:
the skills only say how to use the connector's tools well.

## Support and privacy

Help: [comment-letter-check.vercel.app/support](https://comment-letter-check.vercel.app/support). Privacy: [comment-letter-check.vercel.app/privacy](https://comment-letter-check.vercel.app/privacy).

Independent; not affiliated with the U.S. Securities and Exchange Commission. Made by Brick and Mortar AI LLC.
