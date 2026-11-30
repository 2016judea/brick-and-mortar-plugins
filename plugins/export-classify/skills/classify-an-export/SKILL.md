---
name: classify-an-export
description: Work an item through U.S. export controls with the Export Classify connector, in the regulation's order of review: jurisdiction, candidate ECCNs read against the item's specs, licence by destination, and screening the buyer. Use when someone asks "what is the ECCN for this", "is this EAR99", "ITAR or EAR", "do I need a licence to ship this to X", or "can I sell to this company".
---

# Classify an export

The exporter classifies. Claude's job is to put the deciding paragraphs next to the item's specs so the exporter can see which ones it meets or misses.

## The sequence

1. **Get the item and its specs.** What it is, what it does, and the numbers that matter (frequencies, power, speeds, accuracy, encryption, materials). Ask for the specs: most ECCNs turn on a threshold.
2. **Jurisdiction.** If it could be military or space, `itar_or_ear` first.
3. **Candidate ECCNs.** `classify_export_item` with the description and specs. For each candidate, read its deciding paragraph and threshold against the item's specs and say met, missed or unknown (and what spec would settle it). Read the notes for carve-outs. If none fits, `is_it_ear99` for what has to be ruled out.
4. **Licence by destination.** `export_license_required` with the candidate ECCN and the country. If a licence is needed, `license_exceptions` for that ECCN and country.
5. **Screen the party.** `screen_export_party` with the buyer's name and country.
6. **Foreign-made items:** `de_minimis_calculator`.

## How to present it

- A table of candidates: ECCN, the paragraph, the threshold, the item's value, met or missed.
- Quote regulation text, ECCNs and dates exactly. Link the source.
- Screening hits: show the list, the match and its dates. A name match is a lead to check, not a finding.

## Never

- Present a candidate as the item's classification. Only the exporter, or BIS through a CCATS, classifies.
- Fill a missing spec with a guess.
