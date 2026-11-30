---
name: check-an-eb1a-or-niw-case
description: Walk an EB-1A or EB-2 NIW case through how the USCIS Administrative Appeals Office ruled on similar evidence, criterion by criterion, with the Criteria Check connector. Use when someone describes their achievements or a draft petition and asks "do I qualify for EB-1A", "does my award count", "which criteria can I claim", "is my NIW strong", or "why do these get denied".
---

# Check an EB-1A or NIW case

The useful answer is per criterion: which evidence has held up on appeal, which has failed, and the reason it failed, so the person can strengthen the weak ones.

## The sequence (EB-1A)

1. **Map their evidence to criteria.** Ask for the field and each piece of evidence in their own words (awards, memberships, press, judging, contributions, publications, exhibitions, roles, salary, commercial success). Put each under the criterion it is claimed for.
2. **Whole petition.** `check_eb1a_petition` with every claimed criterion.
3. **Drill into the weak ones.** For a criterion where similar evidence mostly failed, `check_eb1a_criterion` with their exact evidence, then `why_criterion_fails` for the reasons, each with a quoted example.
4. **Final merits.** Meeting three criteria is not the end. `final_merits_denials` for how the second step went in their field.
5. **Read a decision** they want to see with `read_aao_decision`.

## The sequence (NIW)

`check_niw_petition` with the proposed endeavor and the evidence for each prong, then `check_niw_prong` on the weakest prong.

## How to present it

- A table: criterion, their evidence in a line, how similar evidence was ruled (counts), the top failure reason.
- Under it, what would make each weak criterion stronger, from the failure reasons.
- Counts, outcomes and decision ids exactly as returned, each decision linked.
- Say plainly: every decision indexed is an appeal after a denial, because USCIS does not publish approvals. A met share is not their chance of approval.

## Never

- Estimate a probability of approval.
- Present it as legal advice. For a filing, suggest an immigration attorney.
