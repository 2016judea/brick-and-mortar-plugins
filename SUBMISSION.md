# Plugin directory submission kit: Brick & Mortar plugins

> 2026-12-15: the plugins for Bid Basis, Label Precheck, Predicate Finder, Export Classify, H-2A Precheck, Objection Forecast, Criteria Check, Radio Precheck, Exempt Precheck and Comment Letter Check were removed. Their servers were deleted from Vercel (no real use). Their rows below are history.

Filed at claude.ai/directory/manage > Submit new > **Plugin bundle**, one submission per plugin folder (the portal refuses a marketplace with several plugins as one). Rules read 2026-11-29 from claude.com/docs/plugins/submit.md and pre-submission-checklist.md.

- **Repository:** `2016judea/brick-and-mortar-plugins` (public). **Branch:** leave empty (follows `main`).
- **Plugin path:** `plugins/<name>` from the table below.
- **Validate** must show no Blocking finding. Local `claude plugin validate plugins/<name>` passed for all 15 on 2026-11-29. A name built on someone else's brand (Substack in Print) may get a *Policy hold* for a reviewer: that is not a rejection.
- **Icon:** each plugin carries its connector's 512 px icon at `.claude-plugin/icon.png` (added 2026-11-30). The portal takes the icon only once, at first save or submit, so it must be in the repo before Validate.
- **Listing details** are read from `plugin.json` and the plugin README. To change them, edit `catalog.json`, run `python3 scripts/build.py`, push, Re-validate.
- **Data handling:** reads or stores personal data: see the column (default: no). Sends data to services other than its declared connector: **No**. Keeps data: **No** (the plugin stores nothing; the connector's own privacy page covers the server). Intended for people under 18: **No**.
- **Compliance:** contact email is the claude.ai account's; tick all four acknowledgements.
- **How new versions arrive:** GitHub push webhook (default).
- **Pair** each plugin with its MCP connector listing (same org, same server URL) once both exist. A connector still `custom_only` should be filed as a connector first or in the same sitting.
- **Limit:** 10 submissions per org per 24 hours, drafts and withdrawals included. 16 plugins here (15 + Fair Line) need two days: file the ten with a connector already listed first.

| # | Plugin | Plugin path | Server URL | Connector listing | Personal data | Live test 2026-11-29 | Status |
|---|---|---|---|---|---|---|---|
| 1 | Appeal the Denial | `plugins/appeal-the-denial` | https://appeal-the-denial.vercel.app/mcp | published | Yes: the person pastes their own denial letter, which can hold health details; the plugin passes it to the declared connector only and stores nothing. | green | filed 2026-11-30: scan passed, Publish requested, waiting for an Anthropic reviewer (`/directory/manage/plugins/3ea29b7b-c0ae-44e6-b268-0d4c2bd7483e`) |
| 2 | Trademark Knockout | `plugins/trademark-knockout` | https://trademark-knockout.vercel.app/mcp | published | No | loaded, sign-in gated | filed 2026-11-30: scan passed, Publish requested, waiting for an Anthropic reviewer (`/directory/manage/plugins/82a1d561-7d9e-4c90-9aec-3a34e0695a64`) |
| 3 | Trading Harness | `plugins/trading-harness` | https://trading-harness-mcp.vercel.app/mcp | published | Yes: the person pastes their own broker exports; the plugin passes them to the declared connector only and stores nothing. | green | filed 2026-11-30; needs changes 2026-12-01; v1.0.1 (bc1659e) scan passed, Publish requested 2026-12-01, waiting for an Anthropic reviewer (`/directory/manage/plugins/3d905cf4-7353-4f75-876d-2204044513e2`) |
| 4 | Travel Intelligence | `plugins/travel-intelligence` | https://travelintelligence.vercel.app/mcp | published | No | loaded, sign-in gated | filed 2026-11-30: scan passed, Publish requested, waiting for an Anthropic reviewer (`/directory/manage/plugins/f5adba7e-f911-46a0-aeea-3403242be8de`) |
| 5 | Substack in Print | `plugins/substack-in-print` | https://substack-magazine.vercel.app/mcp | in_review | No | green | not yet filed |
| 6 | Bid Basis | `plugins/bid-basis` | https://bid-basis.vercel.app/mcp | in_review | No | loaded, sign-in gated | not yet filed |
| 7 | Label Precheck | `plugins/label-precheck` | https://label-precheck.vercel.app/mcp | in_review | No | green | not yet filed |
| 8 | Predicate Finder | `plugins/predicate-finder` | https://predicatefinder.vercel.app/mcp | custom_only | No | green | not yet filed |
| 9 | Export Classify | `plugins/export-classify` | https://export-classify.vercel.app/mcp | custom_only | No | green | not yet filed |
| 10 | H-2A Precheck | `plugins/h2a-precheck` | https://h2a-precheck.vercel.app/mcp | custom_only | No | green | not yet filed |
| 11 | Objection Forecast | `plugins/objection-forecast` | https://objection-forecast.vercel.app/mcp | custom_only | No | green | not yet filed |
| 12 | Criteria Check | `plugins/criteria-check` | https://criteria-check.vercel.app/mcp | custom_only | The person describes their own evidence; the plugin passes it to the declared connector only and stores nothing. | green | not yet filed |
| 13 | Radio Precheck | `plugins/radio-precheck` | https://radio-precheck.vercel.app/mcp | published | No | green | filed 2026-11-30: scan passed, Publish requested, waiting for an Anthropic reviewer (`/directory/manage/plugins/83288eff-7dce-42ff-9ed3-3c5a2c8208fe`) |
| 14 | Exempt Precheck | `plugins/exempt-precheck` | https://exempt-precheck.vercel.app/mcp | custom_only | No personal data beyond what the person chooses to describe about their organization. | green | not yet filed |
| 15 | Comment Letter Check | `plugins/comment-letter-check` | https://comment-letter-check.vercel.app/mcp | custom_only | No | green | filed 2026-12-10: refused by the org-level block ("Another plugin was refused", the clip plugins withdrawn the same day still count); appeal CASE-5BC23EA0 open (`/directory/manage/plugins/a97fc196-befb-4ff8-ac50-c98bf0c8a0d7`) |
| 16 | Fair Line | repo `2016judea/fair-line-plugin`, path empty | https://fair-line.vercel.app/mcp | in_review | No | built 2026-11-23, not re-tested | not yet filed |

## Filed 2026-11-30

Five plugins whose connectors read Published (the other five daily slots were held for the clipping plugins). Filed from Aidan's Chrome by pid, one background tab. Each: Validate passed (warnings only: `privacyPolicyUrl`/`supportUrl`/`repository`/`documentationUrl` are directory-only fields), data handling per the table, four acknowledgements, Submit; the security scan passed within ~3 minutes and Publish was pressed, which records a request for the Anthropic reviewer. First versions never auto-publish. The plugin Settings tab has no connector-pairing control; pairing is not offered in the portal as of this date. "Collects or transmits user data" is on by default (they call remote MCP servers).

Not filed yet (due 2026-12-01): the ten without a Published connector, and Fair Line.

## Trading Harness review 2026-12-01: needs changes; v1.0.1 fix

Finding read off the review page on 2026-12-01 (v1.0.0, 3eabc9f): **Personal tax answers, no not-advice statement** (blocking, only finding).

v1.0.1 (skills only; no server change needed): a "Not professional tax or investment advice" statement in the plugin description, README, and both skills (`review-my-trades` adds it beside every wash-sale result; `value-a-stock` whenever the person is deciding a trade). "Never" sections became descriptive "Limits".

## Test cases for the portal

Each plugin's command, run once on 2026-11-29 in a fresh `claude -p` session after `claude plugin marketplace add 2016judea/brick-and-mortar-plugins --scope project` and `claude plugin install <name>@brick-and-mortar --scope project`. Logs: `/private/tmp/plugin-tests/<name>/run.jsonl` (not kept).

| Plugin | Command run | Result |
|---|---|---|
| substack-in-print | `/substack-in-print:print-my-substack draculadaily (test run: read the archive once and propose essays, then stop)` | `read_substack_archive, read_substack_post` answered: "Five pieces for a first issue, about 10,000 words, in reading order. I read all five in full." |
| appeal-the-denial | `/appeal-the-denial:appeal Employer plan (ERISA, self-funded). Denial letter dated 2026-11-10, received 2026-11-14: MRI of the lumbar spine denied as not medically necessary. (test run: one tool call, ` | `appeal_deadlines` answered: "The deadline to file your internal appeal is May 13, 2027. That leaves 164 days, counted from November 14, the day you received the letter." |
| bid-basis | `/bid-basis:prevailing-wage electrician in Hennepin, MN Building` | connector loaded; `labor_rate` reached the server and asked for sign-in (OAuth can't complete in `claude -p`) |
| trademark-knockout | `/trademark-knockout:trademark-search Brickline for roasted coffee beans (test run: knockout_search only)` | connector loaded; `knockout_search` reached the server and asked for sign-in (OAuth can't complete in `claude -p`) |
| predicate-finder | `/predicate-finder:find-predicate wrist-worn pulse oximeter measuring SpO2 and pulse rate by reflectance photoplethysmography, for spot-checking adults at home (test run: find_product_code only)` | `find_product_code` answered: "DQA (Oximeter), Class II, 21 CFR 870.2700, 510(k) required. It holds 0.799 of the evidence share. The next code is at 0.065, so nothing else is close and I don'" |
| export-classify | `/export-classify:classify ruggedized handheld GPS receiver, civil L1 C/A code only, max velocity 500 m/s, max altitude 18000 m (test run: classify_export_item only)` | `classify_export_item` answered: "Strongest lead: none of the returned controlled paragraphs fit this receiver on the specs given. The text points to 7A994, but the tool didn't return it as a ca" |
| h2a-precheck | `/h2a-precheck:check-job-order Georgia, blueberry harvest, $14.50 per hour, 2027-04-01 to 2027-06-30, 40 workers, 40 hours per week (test run: one precheck call, list the needs_info terms, do not loop)` | `precheck_h2a_job_order` answered: "Answer these 8 questions (about 2 minutes), then run the check again. The first check found 4 terms that pass, 0 that fail, 0 warnings and 8 that still need inf" |
| label-precheck | `/label-precheck:check-label Malt beverage, 355 ml can. Brand: North Loop. Class: India Pale Ale. 6.5% ALC/VOL. 12 FL OZ. Brewed by North Loop Brewing, Minneapolis, MN. GOVERNMENT WARNING: (1) ACCORDIN` | `precheck_label` answered: "No text fixes are needed. precheck_label ran 27 checks, and none of the North Loop IPA fields broke a rule. Three things still need a person to check the printe" |
| objection-forecast | `/objection-forecast:forecast-objections Texas, personal auto rate filing, +6.9% overall, revised territory factors and a new telematics discount (test run: forecast_filing_objections only)` | `forecast_filing_objections` answered: "Done: forecast returned for your Texas draft. On the 15 closest past Texas filings, the top objection topics were indication (14 of 15), data exhibits (13 of 15" |
| criteria-check | `/criteria-check:check-eb1a Machine learning researcher. Evidence for judging: reviewed 40 papers for NeurIPS and ICML. (test run: check_eb1a_criterion for judging only, skip the mapping confirmation)` | `check_eb1a_criterion` answered: "Judging is the strongest kind of evidence an ML researcher brings. Peer review for AI conferences was found met in 8 of the 10 closest AAO rulings (88.9% of dec" |
| radio-precheck | `/radio-precheck:fcc-plan BLE 5.3 sensor tag, 2402-2480 MHz, +4 dBm conducted, 2 dBi chip antenna, worn on the wrist, has digital logic (test run: fcc_rules_for_my_device only, do not write a file)` | `fcc_rules_for_my_device` answered: "Your rule is 47 CFR 15.247. At +4 dBm conducted you're 26 dB under its 30 dBm limit. This was a test run, so no file was written." |
| trading-harness | `/trading-harness:value KO 70 as of 2026-11-27 (test run: growth_priced_into_stock only, no benchmark)` | `growth_priced_into_stock` answered: "At $70 (your price, dated 2026-11-27), KO needs owner earnings to grow 13.06% a year for 10 years to earn a 10% return. At 8% it needs 8.44%. The tool does not " |
| exempt-precheck | `/exempt-precheck:precheck-nonprofit a community tool library lending tools free to low-income residents of one city, funded by donations, Minnesota nonprofit corporation (test run: precheck_exemption ` | `precheck_exemption` answered: " Precheck results" |
| travel-intelligence | `/travel-intelligence:client-brief Lisbon 2027-05-10 to 2027-05-14, couple in their 60s, food and architecture (test run: get_usage_balance then research_destination only)` | connector loaded; `get_usage_balance` reached the server and asked for sign-in (OAuth can't complete in `claude -p`) |
| comment-letter-check | `/comment-letter-check:sec-precheck "We present Adjusted EBITDA, which excludes stock-based compensation and restructuring costs, as our key performance measure." 10-K, software (test run: find_similar` | `find_similar_sec_comments` answered: "Your sentence matches three kinds of staff comment: the GAAP measure isn't shown with equal or greater prominence, the reconciliation doesn't start at net incom" |

## 2026-12-10: the org-level block outlives a withdrawal

The 5 clip plugins (heistclips-plugins, soundbite-plugin) were withdrawn on Aidan's call. Minutes later a new filing (Comment Letter Check) and a "Submit latest version" on Trademark Knockout were both still refused with "Another plugin was refused". A withdrawal does not lift the block at once; the portal says only "until its result stops counting". Six appeals are open: Trademark Knockout CASE-79A647BD, Appeal the Denial CASE-525C7CD6, Travel Intelligence CASE-C4C0AF7A, Trading Harness CASE-1C43D963, Radio Precheck CASE-B4B85E03, Comment Letter Check CASE-5BC23EA0. A resubmission refused for the same reason keeps its appeal open. The other 10 filings wait: each would be refused and spend a daily slot.
