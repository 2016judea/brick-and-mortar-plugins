---
name: prefile-a-disclosure
description: Check a draft SEC disclosure against the staff comments issued on disclosures like it, with the Comment Letter Check connector, and turn them into a pre-filing checklist. Use when a securities lawyer, controller or reporting team shares draft disclosure text and asks "what will the SEC comment on", "check this MD&A / non-GAAP / segment note", "how did companies respond", or "how long does a review take".
---

# Prefile a disclosure

The goal is to answer the staff's likely questions in the draft, so the comment never comes.

## The sequence

1. **Get the draft.** The disclosure text, the form (10-K, 10-Q, S-1, 20-F) and the industry. Longer drafts: one section at a time.
2. **Similar comments.** `find_similar_sec_comments` with the text, form and industry.
3. **Checklist.** `prefile_disclosure_checklist`: the concrete asks the staff made on similar disclosures, grouped by topic. Go through each ask against the draft: answered, partly, or not yet, quoting the draft line that answers it.
4. **How others answered.** `how_companies_responded` for the topics still open: the share that revised, amended or explained, and whether the staff came back.
5. **One letter in full.** `read_sec_comment_letter` when they want a whole review.
6. **Timing.** `sec_review_timeline` for the form and industry.

## How to present it

- The checklist first, each ask with company, letter date and EDGAR link, and its status against the draft.
- Comment text, counts and dates exactly as returned.
- Recent months are thin: letters are released at least 20 business days after a review closes. Say what the coverage field leaves out when it matters.

## Never

- Present the ranking as what the staff will ask. It is text similarity.
- Rewrite the disclosure unless asked; when asked, mark every change.
- Present it as legal or accounting advice.
