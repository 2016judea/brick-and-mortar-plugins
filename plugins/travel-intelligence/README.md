# Travel Intelligence plugin for Claude

**Live:** https://travelintelligence.vercel.app

For travel advisors: research a destination for a client brief, compare hotels, and check an itinerary actually works.

Travel Intelligence gives travel advisors verified data for covered European cities, from attributable sources and deterministic calculations, grouped by evidence tier. The plugin adds an advisor's workflow from client brief to a checked day-by-day plan: research the destination, shortlist and compare hotels, draft the days, then validate the itinerary before it goes to the client. A Travel Intelligence account is needed; sign in when Claude asks.

## Commands

- `/travel-intelligence:check-itinerary <paste the itinerary with dates>`: Check whether a day-by-day itinerary works: travel times, overlaps, tight transfers and closed venues.
- `/travel-intelligence:client-brief <destination, dates, travellers and what they want>`: From a client brief to researched neighbourhoods, compared hotels and a validated day-by-day itinerary.

## Skills

- `plan-a-client-trip`: Take a travel advisor from a client brief to a checked day-by-day plan with the Travel Intelligence connector: destination research, hotel comparison, then itinerary validation.

## Install

In Claude (web, desktop or mobile): Customize > Plugins, then find it in the directory once it is listed.

In Claude Code:

```
claude plugin marketplace add 2016judea/brick-and-mortar-plugins
claude plugin install travel-intelligence@brick-and-mortar
```

The plugin connects to the Travel Intelligence connector at `https://travelintelligence.vercel.app/mcp`. It holds no server code and no data:
the skills only say how to use the connector's tools well.

## Support and privacy

Help: [travelintelligence.vercel.app/support](https://travelintelligence.vercel.app/support). Privacy: [travelintelligence.vercel.app/privacy](https://travelintelligence.vercel.app/privacy).

Independent. Made by Brick and Mortar AI LLC.
