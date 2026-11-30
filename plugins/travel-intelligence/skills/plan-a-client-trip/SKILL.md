---
name: plan-a-client-trip
description: Take a travel advisor from a client brief to a checked day-by-day plan with the Travel Intelligence connector: destination research, hotel comparison, then itinerary validation. Use when an advisor shares a client brief or asks "where should my clients stay in X", "compare these hotels", "build an itinerary", or "does this itinerary work".
---

# Plan a client trip

The advisor sends the client something they can stand behind. Every fact carries its source and its tier, and the plan is checked before it goes out.

## The sequence

1. **Read the brief.** Destination, dates, travellers, interests, budget, pace, mobility, any must-dos. Ask for missing dates: opening hours depend on them.
2. **Credits.** Call `get_usage_balance` (free) before a run of several calls, and tell the advisor what the run will cost.
3. **Research.** `research_destination` with the brief: neighbourhoods, sights matched to interests with hours on their dates, dining areas.
4. **Hotels.** `compare_hotels`, either the properties the advisor names or a shortlist from the brief's neighbourhood and budget.
5. **Draft the days.** From the research, a day-by-day plan. Label it as your recommendation.
6. **Validate.** `validate_itinerary` with the days. Fix every overlap, tight transfer and closed venue it flags, then validate again until it is clean.

## How to present it

- Keep the evidence tiers distinct: "recorded in OpenStreetMap (last edited …)" for published facts, "estimated" for computed times, editorial classes with their rule, and your own suggestions as your recommendation.
- Quote hours, distances and dates exactly. Show official links and when they were checked, and `hours_last_confirmed` wherever a day depends on opening hours.
- `not_available` (pricing, availability, reviews, events) stays not available: say where the advisor can check.

## Never

- Invent a place's details. Anything in `not_found` or UNLOCATED is reported as such.
- Present a result with `operation_performed: false` as a result: say it did not run, why, and what the advisor can do.

Travel Intelligence needs an account: when the connector asks the advisor to sign in, give them the link and wait.
