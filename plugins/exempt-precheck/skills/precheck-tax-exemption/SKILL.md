---
name: precheck-tax-exemption
description: Before an organization files Form 1023, 1023-EZ or 1024, use the Exempt Precheck connector to see why the IRS turned down organizations like it, check its articles, and pick the right form. Use when someone is starting a nonprofit and asks "can this be a 501(c)(3)", "will the IRS approve us", "what do our articles need", "1023 or 1023-EZ", or "why do applications get denied".
---

# Precheck tax exemption

The value is in the denials: the reasons the IRS gave organizations like this one, and which of them the founder's own plan can avoid before filing.

## The sequence

1. **Describe the organization.** What it is for and what it actually does, who benefits, where the money comes from and goes, the entity type and state, and the exemption sought. Ask for whatever is missing in one message.
2. **Precheck.** `precheck_exemption`: the closest denials and revocations with the grounds quoted, how often each ground appears, likely NTEE codes, and approved peers.
3. **Read the closest letters.** `read_irs_letter` on the two or three nearest denials. Compare their facts with this organization's.
4. **Articles.** If they have articles of incorporation (or an LLC's articles), `check_articles_of_incorporation` for the required 501(c)(3) clauses.
5. **Which form.** `form_1023_ez_eligibility`: ask the worksheet questions, pass the answers. Any yes means the full Form 1023.
6. **Peers.** `approved_nonprofits_like_mine` for recognized organizations doing the same work.

## How to present it

- The grounds that recur, in plain words, each with how often it appears.
- For each ground: whether this organization's description raises it, and what in its plan or documents would answer it.
- Quote the IRS's words (`irs_words`) exactly with the PDF link. Letters marked scanned were read with OCR: check a quote against the PDF before relying on it.

## Never

- Say the organization will be approved or denied, or give approval odds. The IRS does not publish approval rates by kind of organization.
- Present it as legal or tax advice.
