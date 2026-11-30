# Criteria Check plugin for Claude

**Live:** https://criteria-check.vercel.app

Walk an EB-1A or NIW case criterion by criterion against how the AAO ruled on evidence like it.

Criteria Check shows how the USCIS Administrative Appeals Office ruled on evidence like the person's, criterion by criterion, for EB-1A extraordinary ability and the EB-2 national interest waiver. The plugin adds the walk a careful preparer does: every claimed criterion, the reasons similar evidence failed, then the final merits step, with the base-rate caveat said plainly. Not legal advice.

## Commands

- `/criteria-check:check-eb1a <your field and your evidence>`: Check every EB-1A criterion you claim against how the AAO ruled on similar evidence, and what makes the weak ones fail.
- `/criteria-check:check-niw <your proposed endeavor and evidence>`: Check a national interest waiver case against the three Dhanasar prongs, using how the AAO reasoned on similar endeavors.

## Skills

- `check-an-eb1a-or-niw-case`: Walk an EB-1A or EB-2 NIW case through how the USCIS Administrative Appeals Office ruled on similar evidence, criterion by criterion, with the Criteria Check connector.

## Install

In Claude (web, desktop or mobile): Customize > Plugins, then find it in the directory once it is listed.

In Claude Code:

```
claude plugin marketplace add 2016judea/brick-and-mortar-plugins
claude plugin install criteria-check@brick-and-mortar
```

The plugin connects to the Criteria Check connector at `https://criteria-check.vercel.app/mcp`. It holds no server code and no data:
the skills only say how to use the connector's tools well.

## Support and privacy

Help: [criteria-check.vercel.app/support](https://criteria-check.vercel.app/support). Privacy: [criteria-check.vercel.app/privacy](https://criteria-check.vercel.app/privacy).

Independent; not affiliated with USCIS, the AAO or the Department of Homeland Security. Made by Brick and Mortar AI LLC.
