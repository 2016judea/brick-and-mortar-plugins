---
name: precheck-a-job-order
description: Check a draft H-2A job order term by term with the H-2A Precheck connector, close every needs_info item, and finish with past orders, decisions and filing dates. Use when a grower, farm labor contractor or agent shares a draft job order or asks "is my H-2A wage high enough", "will this job order pass", "what's the AEWR", "when do I have to file".
---

# Precheck a job order

The check is only as good as the facts given. The work is the loop: run it, fill what it says it needs, run it again.

## The sequence

1. **Gather the facts.** State, crop or job title and duties, wage and unit, dates of need, workers, hours per week, pay frequency, housing (type, inspected, capacity), daily transport, inbound and outbound travel, meals, tools, the three-fourths guarantee, workers' comp, experience asked. Read them from a pasted order or ask.
2. **Run the check.** `precheck_h2a_job_order`.
3. **Close the gaps.** For every `needs_info` term, ask the person (group the questions in one message), then call again with the answers. Repeat until no term the person cares about is `needs_info`.
4. **Fix list.** Every `fail` first, then `warn`, each with its cite and the fix as returned.
5. **Context.** `similar_h2a_job_orders` for how orders like it went, `h2a_denial_decisions` on any failing term, `h2a_filing_deadlines` from the first date of need.

## How to present it

- Lead with the count: how many terms pass, fail, warn, still need info.
- One line per fail or warn: the term, what the order says, what the rule requires, the cite.
- Wages, dates and counts exactly as returned.
- Say a prevailing wage survey can set a higher floor than the AEWR and is not loaded.

## Never

- Give a chance of approval. Past outcomes describe past orders.
- Present it as legal advice.
