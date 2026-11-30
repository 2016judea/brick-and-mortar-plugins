---
name: check-an-estimate
description: Review a construction estimate against the public record with the Bid Basis connector, then write a cited backup sheet. Use when an estimator shares estimate lines or a spreadsheet and asks "check this estimate", "are my labor rates below prevailing wage", "is this material price stale", "escalate this", or "build the backup".
---

# Check an estimate

An estimator owns the bid. Bid Basis gives them evidence, and Claude's job is to put every flag in front of them with its record so they can decide in minutes.

## The sequence

1. **Get the project facts first:** state, county, whether it is a public (Davis-Bacon) job and its construction type, the price basis date, the bid date, the duration, and whether escalation is carried in markup. Ask for whichever ones are missing; the checks depend on them.
2. **Put the lines in.** Read the estimate (pasted, CSV or spreadsheet) into lines: description, quantity, unit, unit price, extended, and for labor the trade and rate. Keep their wording.
3. **Check it.** `check_estimate` with the project and every line.
4. **Drill into each flag.** Labor below prevailing wage: `labor_rate` for the trade and county. A stale material price: `escalate` from the price basis date to the bid date. A unit problem: `unit_math`.
5. **Write the backup.** `export_backup` with the same project and lines. Show the markdown, and offer the CSV as a file.

## How to present it

- One section per flag: the line, the evidence (wage determination number, modification and date, or the PPI series with both index values and months), the link.
- Say what could not be checked and why, from the result.
- Keep prevailing wage (what a public job must pay) and market wage (what the trade earns) apart.
- A PPI is a national producer index, not a local quote: an escalated figure "moved by the index".

## Never

- Call the bid right or wrong. Flags are evidence; the estimator decides.
- Round a rate or fill a `not_available` with a number from memory.
- Rewrite the figures in the backup sheet.

Bid Basis needs a free account: when the connector asks the person to sign in, give them the link and wait.
