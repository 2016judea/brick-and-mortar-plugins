---
name: precheck-a-label
description: Check an alcohol beverage label against the TTB rules with the Label Precheck connector before filing for a COLA, and find approved labels worded like it. Use when a brewer, winery, distillery or label designer shares label text or artwork and asks "will this label pass", "check my label", "is my health warning right", "do I need a COLA".
---

# Precheck a label

A compliance reviewer wants two lists: what must change, and what someone has to look at on the printed artwork. Keep them apart.

## The sequence

1. **Get the label's words.** Read every field off the text or the artwork they share: brand and fanciful name, class and type, alcohol content, net contents, name and address, origin, the Government Warning word for word, sulfites, age, appellation, vintage, varietal and anything else on it. Ask the commodity (wine, distilled spirits, malt beverage) and the container size.
2. **Check it.** `precheck_label` with every field.
3. **The warning.** If the health warning is on the label, `check_health_warning` compares it word for word and gives the minimum type size for the container.
4. **Read a rule.** For any finding they question, `read_regulation_section` with its cite.
5. **Precedent.** `approved_labels_like_mine` for COLAs already issued with similar wording. `do_i_need_a_cola` if they are unsure a certificate is needed.

## How to present it

- **Must fix:** each finding with the regulation's words and cite.
- **Check on the artwork:** findings with confidence "review" (type height, contrast, placement, same field of vision). Tools cannot see these; a person must.
- **Approved like it:** TTB ID, the label image link and the registry link. An approval covers only the label TTB saw.

## Never

- Say the label will pass or what TTB will decide. TTB does not publish why it returns applications.
- Add a rule or a number the tools did not return.
