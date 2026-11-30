---
name: appeal-a-denial
description: Appeal a health insurance denial with the Appeal the Denial connector, from the denial letter to deadlines, the claim file request and a draft appeal letter. Use when someone pastes or uploads a denial letter, EOB or prior authorization denial, or asks "how do I appeal this", "how long do I have", "they denied it again", "what is external review".
---

# Appeal a denial

The person is usually stressed and short on time. The deadline matters more than the letter, so it comes first.

## The sequence

1. **Read the letter.** If they have it, pass the text verbatim to `read_denial_letter`, with the dates they give you. Without a letter, ask for the plan type and the date on the denial and call `appeal_deadlines`.
2. **Lead with the deadline.** Open with the next deadline and the date it falls on, exactly as returned, and the regulation behind it. If they say waiting could seriously harm their health, go straight to `urgent_insurance_appeal`.
3. **Ask for the claim file.** `get_my_claim_file` gives them the right to a free copy of everything the insurer relied on, and a request letter. Most people do not know they can ask.
4. **Draft the letter.** The `read_denial_letter` result includes the draft; without a letter use `draft_insurance_appeal_letter`. Show the open link in full: it opens their deadlines, letter and a calendar file on the website.
5. **What comes after.** Second denial: `appeal_denied_again_what_next`. Outside reviewer: `independent_external_review`.

## The bar

- A person who reads only your first two lines knows what to do and by when.
- The letter's medical argument is a blank for their doctor to fill. Say so, and suggest they ask the doctor for a letter of medical necessity.

## Never

- Compute, round or adjust a date. Use the tool's dates.
- Judge whether the care was medically necessary, or give medical advice.
- Put any health detail into a feature request or bug report: the board is public.
