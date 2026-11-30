# Radio Precheck plugin for Claude

**Live:** https://radio-precheck.vercel.app

Turn a radio device's specs into an FCC compliance plan: rules, tests, authorization route, RF exposure, labels and similar grants.

Radio Precheck maps a device's radio specs to the FCC rules that apply, read from eCFR, the tests a lab will run, the authorization route, the RF exposure screen, the label text, and the equipment authorizations the FCC has granted for similar devices. The plugin adds the plan a hardware team needs before booking a lab, built in one pass from those tools. Not a grant and not engineering advice.

## Commands

- `/radio-precheck:fcc-plan <the device's radios and specs, or a datasheet>`: From a device's radio specs to an FCC compliance plan: rules, tests, authorization route, RF exposure, label and similar grants.

## Skills

- `plan-fcc-compliance`: Build an FCC compliance plan for a radio device with the Radio Precheck connector: rule parts, lab tests, authorization route, RF exposure, label text and similar grants, in one pass.

## Install

In Claude (web, desktop or mobile): Customize > Plugins, then find it in the directory once it is listed.

In Claude Code:

```
claude plugin marketplace add 2016judea/brick-and-mortar-plugins
claude plugin install radio-precheck@brick-and-mortar
```

The plugin connects to the Radio Precheck connector at `https://radio-precheck.vercel.app/mcp`. It holds no server code and no data:
the skills only say how to use the connector's tools well.

## Support and privacy

Help: [radio-precheck.vercel.app/support](https://radio-precheck.vercel.app/support). Privacy: [radio-precheck.vercel.app/privacy](https://radio-precheck.vercel.app/privacy).

Independent; not affiliated with or endorsed by the Federal Communications Commission. Made by Brick and Mortar AI LLC.
