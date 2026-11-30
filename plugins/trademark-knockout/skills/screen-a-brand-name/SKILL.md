---
name: screen-a-brand-name
description: Run a trademark knockout search on a proposed brand name with the Trademark Knockout connector, then read how examiners treat names like it and save a report for an attorney. Use when someone asks "can I use this name", "is this name trademarked", "trademark search for X", "will this get refused", or is choosing between candidate names.
---

# Screen a brand name

A knockout search finds the obvious conflicts early, before money goes into a name. It is never a clearance.

## The sequence

1. **Get the goods.** Ask what the name will be used on, in a sentence. The goods decide the classes and half the conflict. Ask for a translation if the name is not English.
2. **Search.** `knockout_search` with the mark, the goods and the classes if they know them.
3. **Open the closest.** `mark_detail` on the top candidates whose goods overlap. Read their status, owner and goods back in plain words.
4. **How examiners treat it.** `refusal_outlook` for the share of comparable applications that drew an office action, a disclaimer or a descriptiveness refusal. If the name describes the product, `descriptiveness_check`. For a named obstacle, `how_others_overcame`.
5. **Board history.** `cited_before` when a close mark has been fought over at the TTAB.
6. **Save it.** `export_report` returns the knockout report as Markdown for an attorney. In Claude Code, write it to a file.

## How to present it

- Lead with the closest candidates, and say why each surfaced (match reasons and goods overlap), with its TSDR link.
- Several names: one short row each (closest conflict, goods overlap, outlook), then the one with the clearest path, and why.
- Say the data date (`data_through`) and what the search cannot see: common-law use, state registrations, filings after the data date.

## Never

- Say a name is clear, available, safe or registrable, or that there is no conflict.
- Change a score, date or status from how it was returned.

For anything they will rely on, suggest a trademark attorney review the report.

Trademark Knockout needs a free account: when the connector asks the person to sign in, give them the link and wait.
