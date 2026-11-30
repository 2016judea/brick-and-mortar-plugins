---
name: plan-fcc-compliance
description: Build an FCC compliance plan for a radio device with the Radio Precheck connector: rule parts, lab tests, authorization route, RF exposure, label text and similar grants, in one pass. Use when a hardware team shares a device's radios or specs and asks "what FCC rules apply", "what tests do we need", "certification or SDoC", "do we need SAR", "can we use a certified module", or "what goes on the label".
---

# Plan FCC compliance

The deliverable is a plan a hardware team can take to a test lab: every radio, its rule, its tests and its route, in one document.

## The sequence

1. **Get the radios.** For each: frequencies, technology (Wi-Fi, BLE, LTE band, LoRa…), conducted or radiated output power, antenna gain, plus whether the device has digital logic, how close it sits to a body, whether it uses a certified module (and its FCC ID), and the market (consumer or commercial). A BOM, datasheet or spec sheet is fine; read the numbers off it.
2. **Rules.** `fcc_rules_for_my_device`: the 47 CFR sections, headline limits and a check of the stated power.
3. **Tests.** `fcc_tests_required`: the measurements, standards and KDBs.
4. **Route.** `certification_or_sdoc` for each part of the device. With a module, `using_a_certified_module` with its FCC ID.
5. **RF exposure.** `do_i_need_sar_testing` with power, frequency and body distance.
6. **Label and manual.** `fcc_label_requirements`.
7. **Precedent.** `similar_fcc_grants` and `tcbs_for_my_device` for who has granted devices like it.

## How to present it

A plan with one heading per step above. Each rule with its section number and eCFR link; each limit and count exactly as returned. Where the design is near a limit, point to `fcc_rule_text` for the section, which governs. In Claude Code, write the plan to a Markdown file in the project.

## Never

- Present a field-strength figure as measured: it is computed from EIRP in free space.
- Say a device will be granted. Only a TCB or the FCC grants certification.
- Add a rule or a number the tools did not return.
