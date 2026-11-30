---
name: prepare-a-rate-filing
description: Review a draft insurance rate, rule or form filing with the Objection Forecast connector before it goes to the department, and turn past objection letters into a pre-filing checklist. Use when someone at an insurer or a filing consultant describes a draft filing and asks "what will Texas object to", "what should I include", "how long will this take", or "what does this reviewer usually ask".
---

# Prepare a rate filing

The goal is fewer objection rounds: every ask reviewers sent on filings like this one, answered in the filing before it goes in.

## The sequence

1. **Describe the draft.** State, filing type (rate, rule, form), product, the rate change, the company, the reviewer if known, and what the filing does in a few sentences. Attachment names help.
2. **Forecast.** `forecast_filing_objections`: the objection topics the closest past filings drew, how many of the 15 nearest drew each, against the state's base rate.
3. **Read the closest filings.** `similar_past_filings`, with their objection items verbatim.
4. **Checklist.** `prefile_checklist` turns the topics into the asks reviewers actually sent. Go through it with the person line by line: covered in the draft, or not yet.
5. **Reviewer and timing.** `reviewer_objection_profile` if the reviewer is known; `filing_approval_timeline` for the state and filing type.

## How to present it

- The ranked topics first, each with its count out of 15 and the state base rate.
- The checklist as a list they can tick, each line with its source filing and date.
- Objection text, counts and dates exactly as returned.
- Outside coverage (today: personal auto, Texas and California), say so plainly.

## Never

- Present the forecast as what the department will decide. It is what similar filings drew.
- Give legal or actuarial advice.
