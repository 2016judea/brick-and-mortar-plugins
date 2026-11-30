---
name: find-a-predicate
description: Research a 510(k) with the Predicate Finder connector, from the FDA product code to a shortlist of candidate predicates with their summaries, lineage and recalls. Use when someone describes a new medical device and asks "what product code is this", "find predicates for my device", "is K123456 a good predicate", "who cited this device", or is preparing a 510(k).
---

# Find a predicate

The output is the shortlist a regulatory affairs lead would want on their desk before a pre-sub: few candidates, each one read, each one checked.

## The sequence

1. **Get the description.** Device name, indications for use and the technology, in the person's words. A pasted intended-use statement or spec sheet is best.
2. **Product code.** `find_product_code`. Show the top codes with class, regulation and whether a 510(k) is required. If two codes are close, say what decides between them and ask.
3. **Candidates.** `find_predicate_devices` with the description and the chosen code.
4. **Read the top three to five.** For each: `read_510k_summary` (indications, technology, testing), `predicate_recalls` with the family, and `predicate_lineage` if it leans on an old chain. `clearance_details` for dates and who cites it.
5. **Shortlist.** One block per candidate: K-number, device, maker, decision date, how close the intended use and technology are, in the summary's own words, recalls, and the FDA page and summary PDF links.

## The bar

- Every candidate on the shortlist has had its summary read. A ranked list straight from the tool is the start, not the answer.
- Differences in intended use or technology called out, because those become the questions the FDA asks.
- Recalls named on any candidate and its family, before it is cited.

## Never

- Say a device is substantially equivalent, or that a predicate is acceptable: that is FDA's decision.
- Change a K-number, code, date or count from how it was returned.
- Fill what the coverage field says is out of scope.
