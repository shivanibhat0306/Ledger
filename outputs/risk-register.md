# Procurement audit planning: risk register

*Generated 2026-12-10 from `rules.json`, `analytics.json`, `history.json` via `risk-ratings.json`. Status: DRAFT for auditor review (Phase 2 gate). Every rating below cites a rule, a named metric or a history item; all figures are inserted from analytics.json by the builder.*

**Indicators, not findings.** Every risk describes a pattern in public data or a control to test. Nothing here asserts wrongdoing by the council, a department, an officer or a supplier.

## Scoring scale

Council scale from `risk-management-strategy-2024-27.pdf` (p.18): likelihood 1–5 × impact 1–5, read from the 5×5 matrix; bands from Table 4.

| Likelihood | Label | Definition |
|---|---|---|
| 1 | Rare | Risk is very rare and highly unlikely to occur within a 12 month period (–<2%) |
| 2 | Unlikely | Risk is unlikely to occur within a 12 month period (2% - 29%) |
| 3 | Likely | Risk is likely to occur within a 12 month period (30% - 69%) |
| 4 | Almost Certain | Risk is almost certain to occur within a 12 month period (70% - 99%) |
| 5 | Certain | Risk will occur within a 12 month period (100%) |

| Impact | Label | Financial band | Compliance descriptor |
|---|---|---|---|
| 1 | Negligible | Less than 0.01% annual WBC budget £17.5k | Negligible possibility of legal challenge or regulatory interest |
| 2 | Minor | 0.01% 0.1% of annual WBC budget £17.5k £175k | Low possibility of legal challenge. Low possibility regulatory interest |
| 3 | Medium | 0.1% - 0.3% annual WBC budget £175k -500k | Reasonable possibility of successful legal challenge. Reasonable possibility of regulatory interest. |
| 4 | Major | 0.25% - 1% annual WBC budget £500k £2M | High possibility of legal challenge. High possibility of regulatory intervention. |
| 5 | Critical | > 1% annual WBC budget >£2m | Probable legal challenge with penalties. Probable regulatory intervention. |

| Band | Scores | Escalation |
|---|---|---|
| Extreme | 15 -25 | Add to Corporate Risk Register and mitigation action. |
| Medium - High | 8-12 | Seek assurance that identified controls are effective |
| Moderate | 4-6 | None |
| Low | Up to 3 | None |

> Recommended in scope when the matrix score is 8 or more, the council's band whose response is 'Seek assurance that identified controls are effective'. The council's documents disagree on the Corporate Risk Register trigger (score 9 in Figure 4, the 15–25 band in Table 4; see D-03); this register marks both.

> Figure 4 corporate-register rule: score ≥ 9. Marked per risk below as "CRR rule".

## Summary

| ID | Risk | L | I | Score | Matrix label | Band | CRR rule | Recommend in scope |
|---|---|---|---|---|---|---|---|---|
| R-6 | Duplicate payments | 4 | 5 | 20 | Extreme | Extreme | yes | yes |
| R-2 | Splitting to avoid a threshold | 4 | 3 | 12 | High | Medium - High | yes | yes |
| R-5 | Spend over the awarded value | 3 | 4 | 12 | High | Medium - High | yes | yes |
| R-1 | Quotes and tenders at the thresholds | 3 | 3 | 9 | High | Medium - High | yes | yes |
| R-10 | Grants | 3 | 3 | 9 | High | Medium - High | yes | yes |
| R-3 | High-value suppliers without evidence of a compliant award | 3 | 3 | 9 | High | Medium - High | yes | yes |
| R-4 | Spend on contracts past their expiry | 3 | 3 | 9 | High | Medium - High | yes | yes |
| R-7 | Care and education placements and their exemption | 3 | 3 | 9 | High | Medium - High | yes | yes |
| R-9 | Key Decision and delegated-authority approvals at the higher bands | 2 | 4 | 8 | High | Medium - High | no | yes |
| R-8 | Waivers and exceptions | 2 | 3 | 6 | Moderate | Moderate | no | no |

## Risks

### R-6: Duplicate payments

**Theme:** Payments of the same amount to the same supplier close together  
**Score:** 20 (Extreme; band Extreme)

**Risk.** Groups of payments of the same amount to the same supplier occur in the same payment run or within days of each other, which may indicate duplicate payments; many groups are placement payments, where repeated identical amounts can be regular charges, so each group is a prompt to check the invoices.

**Likelihood 4 (Almost Certain).** The duplicates test found 527 same-run groups [metric:$.tests.duplicates.same_timestamp.groups] and 265 near-date groups [metric:$.tests.duplicates.different_time.groups] with no caveat and no exemption on the block, so it scores 4; the test lists no rule, and the payment control was last audited as Accounts Payable with Reasonable Assurance, which is not adverse [history:AUD-15].

**Impact 5 (Critical; driving column: financial).** The potential excess in same-run groups, 3,722,011.84 [metric:$.tests.duplicates.same_timestamp.potential_excess_gbp], falls in the council's Critical financial band [history:scoring_method], the consequence being money paid out twice.

**Evidence.**

- [metric:$.tests.duplicates.same_timestamp.groups] = **527**, same-run groups
- [metric:$.tests.duplicates.same_timestamp.potential_excess_gbp] = **3,722,011.84**, potential excess, same-run groups
- [metric:$.tests.duplicates.same_timestamp.placement_groups] = **482**, same-run groups that are placement payments
- [metric:$.tests.duplicates.same_timestamp.general_procurement_groups] = **33**, same-run groups that are general procurement
- [metric:$.tests.duplicates.different_time.groups] = **265**, near-date groups
- [metric:$.tests.duplicates.different_time.potential_excess_gbp] = **3,200,774.05**, potential excess, near-date groups
- [history:AUD-15] Accounts Payable, Reasonable Assurance (audit-completed-work-2025-26-q3.pdf, p.1)
- [history:AUD-03] Bank Reconciliation, Substantial Assurance (audit-completed-work-2024-25-annual.pdf, p.1)
- [history:scoring_method] council impact scale, financial column (risk-management-strategy-2024-27.pdf, p.18)

**Proposed focus.** For a sample of groups, split between general procurement and placements, match each payment to a distinct valid invoice and test the duplicate-payment controls in accounts payable.  
**Sample source:** `outputs/analytics-full/duplicates-groups.csv`

### R-2: Splitting to avoid a threshold

**Theme:** Series of payments to one supplier that together reach a threshold none reaches alone  
**Score:** 12 (High; band Medium - High)

**Risk.** General procurement payments to the same supplier fall within short windows where each payment is below a threshold but together they reach it, which may indicate a requirement being split into smaller purchases; the pattern is a prompt to check whether the purchases were one requirement.

**Likelihood 4 (Almost Certain).** The split purchases test found 321 general procurement windows [metric:$.tests.split_purchases.headline_general_procurement_windows], 66 of them at the three-quote threshold [metric:$.tests.split_purchases.by_threshold.T25000.general_procurement.windows], with placements counted separately and no caveat on the block, so the pattern the anti-avoidance rule addresses [rule:CPR-13] scores 4 with no adverse audit on the theme [history:AUD-01].

**Impact 3 (Medium; driving column: compliance).** A split requirement that escapes the quote, tender or approval rules [rule:CPR-13] [rule:CPR-65] fits the council's Medium compliance descriptor, a reasonable possibility of successful legal challenge or regulatory interest [history:scoring_method], scored by the impact_scale score field [history:D-01].

**Evidence.**

- [metric:$.tests.split_purchases.headline_general_procurement_windows] = **321**, general procurement windows, all tested thresholds
- [metric:$.tests.split_purchases.by_threshold.T1000.general_procurement.windows] = **116**, general procurement windows at the one-quote threshold
- [metric:$.tests.split_purchases.by_threshold.T5000.general_procurement.windows] = **135**, general procurement windows at the tender-publication threshold
- [metric:$.tests.split_purchases.by_threshold.T25000.general_procurement.windows] = **66**, general procurement windows at the three-quote threshold
- [metric:$.tests.split_purchases.by_threshold.T500000.general_procurement.windows] = **4**, general procurement windows at the Key Decision threshold
- [rule:CPR-13] clause 6.16 (p.5): "There shall be no artificial splitting or disaggregation of a contract to avoid the application of the provisions of the Procurement Legislation and/or these Ru…"
- [rule:CPR-65] clause App B row B1 (p.12): "Invitations to quote must be sent via the Procurement Portal to at least three appropriate sources, including at least one SME* or VCSE* organisation and one lo…"
- [history:AUD-01] Contract Letting, Reasonable Assurance (audit-completed-work-2024-25-annual.pdf, p.1)

**Proposed focus.** For a sample of general procurement windows, test whether the payments were one requirement and, if so, whether the procurement route for the combined value was followed.  
**Sample source:** `outputs/analytics-full/split-purchases-windows.csv`

### R-5: Spend over the awarded value

**Theme:** Spend running ahead of the contract's award rate  
**Score:** 12 (High; band Medium - High)

**Risk.** For some suppliers matched to a single live contract, the estimated spend rate is well above the contract's average award rate, which may indicate a variation or extension that needs approval; it is a prompt to check the contract file.

**Likelihood 3 (Likely).** The spend-versus-award test flagged 8 of 19 suppliers compared [metric:$.tests.spend_vs_award.flagged], but the block carries the caveat that a variation, extension or uneven profile can explain the ratio [metric:$.tests.spend_vs_award.caveat], so the result is qualified (3) against the variation approval rule [rule:CPR-73].

**Impact 4 (Major; driving column: financial).** The flagged suppliers' spend in the period, 736,650.97 [metric:$.tests.spend_vs_award.flagged_total_gbp], falls in the council's Major financial band [history:scoring_method], the consequence being payments beyond the approved contract value [rule:CPR-73].

**Evidence.**

- [metric:$.tests.spend_vs_award.suppliers_compared] = **19**, suppliers compared with a single live notice
- [metric:$.tests.spend_vs_award.flagged] = **8**, suppliers whose spend rate exceeds the flag ratio
- [metric:$.tests.spend_vs_award.flagged_total_gbp] = **736,650.97**, spend with flagged suppliers in the period
- [metric:$.tests.spend_vs_award.caveat] = **The ratio compares an annualised estimate of three-month spend to an average award rate; a variation, extension or uneven profile can explain it.**, the test's caveat
- [rule:CPR-73] clause App C row E (p.14): "For contract value below the Threshold prior written approval from the Monitoring Officer and S151 Officer is required. For contract value greater than the Thre…"
- [history:scoring_method] council impact scale, financial column (risk-management-strategy-2024-27.pdf, p.18)

**Proposed focus.** For each flagged supplier, compare cumulative payments with the awarded value and test whether any variation or extension was approved before the spend exceeded it.  
**Sample source:** `outputs/analytics-full/spend-vs-award.csv`

### R-1: Quotes and tenders at the thresholds

**Theme:** Payments clustering just below a quote or tender threshold  
**Score:** 9 (High; band Medium - High)

**Risk.** Payments cluster just below the council's quote and tender thresholds, which may indicate that the required quotes or tenders are not always being sought; much of the cluster is care and education placement spend, which the rules treat separately.

**Likelihood 3 (Likely).** The threshold clustering test flagged 731 payments in the bands just below the thresholds [metric:$.tests.threshold_clustering.rows_flagged], but the flagged population includes 292 placement payments below the tender-publication threshold [metric:$.tests.threshold_clustering.by_threshold.T5000.tag_split.care_or_education_placement.rows] that the placements exemption covers [rule:CPR-74], so the result is qualified (3) against the quote rules [rule:CPR-64] [rule:CPR-65]; no adverse audit on this theme, as Contract Letting gave Reasonable Assurance [history:AUD-01].

**Impact 3 (Medium; driving column: compliance).** Quotes or tenders not sought where the rules require them [rule:CPR-64] [rule:CPR-65] [rule:CPR-07] fits the council's Medium compliance descriptor, a reasonable possibility of successful legal challenge or regulatory interest [history:scoring_method], scored by the impact_scale score field because the strategy's tables disagree on Medium's number [history:D-01].

**Evidence.**

- [metric:$.tests.threshold_clustering.rows_flagged] = **731**, payments flagged just below a threshold
- [metric:$.tests.threshold_clustering.by_threshold.T1000.below_count] = **323**, payments just below the one-quote threshold
- [metric:$.tests.threshold_clustering.by_threshold.T5000.below_count] = **363**, payments just below the tender-publication threshold
- [metric:$.tests.threshold_clustering.by_threshold.T25000.below_count] = **45**, payments just below the three-quote threshold
- [metric:$.tests.threshold_clustering.by_threshold.T5000.tag_split.care_or_education_placement.rows] = **292**, placement payments in the band below the tender-publication threshold
- [rule:CPR-64] clause App B row A (p.12): "At least one quote must be sought from an appropriate source."
- [rule:CPR-65] clause App B row B1 (p.12): "Invitations to quote must be sent via the Procurement Portal to at least three appropriate sources, including at least one SME* or VCSE* organisation and one lo…"
- [rule:CPR-07] clause 5.2 (p.3): "Details of every invitation to tender for contracts to provide goods and/or services with a value that exceeds £5,000."
- [rule:CPR-74] clause App C row F (p.15): "Service Directors must ensure that a record of the reasons for the choice of provider is maintained on the individual’s case notes."
- [history:AUD-01] Contract Letting, Reasonable Assurance (audit-completed-work-2024-25-annual.pdf, p.1)
- [history:D-01] D-01

**Proposed focus.** Test whether quotes or tenders were obtained and recorded, as the band requires, for a sample of non-placement payments just below each threshold.  
**Sample source:** `outputs/analytics-full/threshold-clustering.csv`

### R-10: Grants

**Theme:** Grant payments and the award route behind them  
**Score:** 9 (High; band Medium - High)

**Risk.** Many recipients are paid mainly grants above the lowest quote threshold, and the payment data cannot show whether each grant followed an approved award route; this is a prompt to check grant decisions and agreements.

**Likelihood 3 (Likely).** The high-value supplier test counts 191 recipients paid mainly grants [metric:$.tests.high_value_suppliers.by_dominant_tag.grant.suppliers], a population rather than a flag of non-compliance, so the result is qualified (3) against the decision and quote rules [rule:CPR-02] [rule:CPR-64].

**Impact 3 (Medium; driving column: compliance).** A grant paid without a decision of the council or an authorised decision maker [rule:CPR-02] fits the council's Medium compliance descriptor, a reasonable possibility of successful legal challenge or regulatory interest [history:scoring_method], scored by the impact_scale score field [history:D-01].

**Evidence.**

- [metric:$.tests.high_value_suppliers.by_dominant_tag.grant.suppliers] = **191**, recipients paid mainly grants
- [metric:$.tests.high_value_suppliers.by_dominant_tag.grant.total_gbp] = **6,113,903.01**, spend with those recipients in the period
- [rule:CPR-02] clause 4.1 (p.2): "All contracts must be in accordance with a decision:"
- [rule:CPR-64] clause App B row A (p.12): "At least one quote must be sought from an appropriate source."
- [history:RT-01] council risk theme: pressure on the council's finances (risk-management-strategy-2024-27.pdf, p.11)

**Proposed focus.** For a sample of grant recipients, test whether each grant rests on an approved decision, a grant agreement and the route the rules require.  
**Sample source:** `outputs/analytics-full/high-value-suppliers.csv`

### R-3: High-value suppliers without evidence of a compliant award

**Theme:** Suppliers paid above the publication threshold with no matching contract notice  
**Score:** 9 (High; band Medium - High)

**Risk.** Many suppliers paid above the contract-notice publication threshold have no exactly matching notice in the published contracts data, which is a prompt to check the council's own contract register and award records, never evidence of off-contract spend.

**Likelihood 3 (Likely).** The off-contract test found 626 of 671 suppliers without an exact notice match [metric:$.tests.off_contract.no_exact_match], but the block carries the caveat "A missing contract notice is a prompt to check the council's register, never evidence of off-contract spend." [metric:$.tests.off_contract.caveat], so the result is qualified (3) against the publication rules [rule:CPR-65] [rule:CPR-66].

**Impact 3 (Medium; driving column: compliance).** A contract awarded without the required quotes and published notice [rule:CPR-65] [rule:CPR-66] fits the council's Medium compliance descriptor, a reasonable possibility of successful legal challenge or regulatory interest [history:scoring_method], scored by the impact_scale score field [history:D-01].

**Evidence.**

- [metric:$.tests.off_contract.suppliers_tested] = **671**, suppliers tested at or above the publication threshold
- [metric:$.tests.off_contract.no_exact_match] = **626**, suppliers with no exact notice match
- [metric:$.tests.off_contract.near_candidates] = **39**, near-match candidates for manual checking
- [metric:$.tests.off_contract.caveat] = **A missing contract notice is a prompt to check the council's register, never evidence of off-contract spend.**, the test's caveat
- [metric:$.tests.high_value_suppliers.by_dominant_tag.general_procurement.suppliers] = **490**, context: high-value suppliers whose spend is mainly general procurement
- [metric:$.contracts.coverage_note] = **Contracts Finder carries only awards above its publication threshold; it is a notice export, not a register.**, coverage of the contracts data
- [rule:CPR-65] clause App B row B1 (p.12): "Invitations to quote must be sent via the Procurement Portal to at least three appropriate sources, including at least one SME* or VCSE* organisation and one lo…"
- [rule:CPR-66] clause App B row B2 (p.12): "Invitations to quote must be sent via the Procurement Portal to at least three appropriate sources, including at least one SME* or VCSE* organisation and one lo…"
- [history:AUD-01] Contract Letting, Reasonable Assurance (audit-completed-work-2024-25-annual.pdf, p.1)

**Proposed focus.** For a sample of suppliers with no matching notice, check the council's contract register and award file for evidence of the required quotes, award decision and published notice.  
**Sample source:** `outputs/analytics-full/off-contract.csv`

### R-4: Spend on contracts past their expiry

**Theme:** Payments to suppliers whose only matched notices ended before the period  
**Score:** 9 (High; band Medium - High)

**Risk.** Some suppliers were paid in the period although every contract notice matched to them had ended before it, which is a prompt to check whether an extension was approved and recorded.

**Likelihood 3 (Likely).** The expired-notice test found 8 suppliers paid after every matched notice had ended [metric:$.tests.expired_notice_spend.suppliers], but the block carries a caveat that an extension may exist that the published data does not show [metric:$.tests.expired_notice_spend.caveat], so the result is qualified (3) against the extension approval rule [rule:CPR-72].

**Impact 3 (Medium; driving column: compliance).** Continuing a contract past its term without the extension approval the rules require [rule:CPR-72] fits the council's Medium compliance descriptor, a reasonable possibility of successful legal challenge or regulatory interest [history:scoring_method], scored by the impact_scale score field [history:D-01].

**Evidence.**

- [metric:$.tests.expired_notice_spend.suppliers] = **8**, suppliers paid after every matched notice ended
- [metric:$.tests.expired_notice_spend.total_gbp] = **243,364.42**, spend with those suppliers in the period
- [metric:$.tests.expired_notice_spend.caveat] = **A missing contract notice is a prompt to check the council's register, never evidence of off-contract spend. An extension may exist that Contracts Finder does not show.**, the test's caveat
- [rule:CPR-72] clause App C row D (p.14): "Approval of the S151 Officer"
- [history:AUD-01] Contract Letting, Reasonable Assurance (audit-completed-work-2024-25-annual.pdf, p.1)

**Proposed focus.** For each flagged supplier, test whether an extension or new award was approved by the S151 Officer and recorded before the payments were made.  
**Sample source:** `outputs/analytics-full/expired-notice-spend.csv`

### R-7: Care and education placements and their exemption

**Theme:** Placement spend under the Appendix C exemption  
**Score:** 9 (High; band Medium - High)

**Risk.** A large share of spend is care and education placements, which the rules exempt from competition on condition that the reasons for the choice of provider are recorded and that higher-value arrangements go to the relevant board; the payment data cannot show whether those conditions were met.

**Likelihood 3 (Likely).** Placement payments form 225 windows reaching the three-quote threshold [metric:$.tests.split_purchases.by_threshold.T25000.placements.windows] and 31 payments just below it [metric:$.tests.threshold_clustering.by_threshold.T25000.tag_split.care_or_education_placement.rows], scored as qualified (3) because the placements exemption permits this spend outside competition [rule:CPR-74]; the related care purchasing audit gave Reasonable Assurance, which is not adverse [history:AUD-18].

**Impact 3 (Medium; driving column: compliance).** An exemption applied without the recorded reasons or board approval the rules require [rule:CPR-74] [rule:CPR-75] fits the council's Medium compliance descriptor, a reasonable possibility of successful legal challenge or regulatory interest [history:scoring_method], scored by the impact_scale score field [history:D-01].

**Evidence.**

- [metric:$.tests.split_purchases.by_threshold.T25000.placements.windows] = **225**, placement windows at the three-quote threshold
- [metric:$.tests.split_purchases.by_threshold.T25000.placements.gbp] = **19,773,655.01**, placement spend in those windows
- [metric:$.tests.threshold_clustering.by_threshold.T25000.tag_split.care_or_education_placement.rows] = **31**, placement payments just below the three-quote threshold
- [metric:$.tests.high_value_suppliers.by_dominant_tag.care_or_education_placement.suppliers] = **367**, high-value suppliers whose spend is mainly placements
- [rule:CPR-74] clause App C row F (p.15): "Service Directors must ensure that a record of the reasons for the choice of provider is maintained on the individual’s case notes."
- [rule:CPR-75] clause App C closing note (p.15): "In the interests of clarity where an exemption is applied all contracts with an annual or total value of more than the Threshold must be approved by the relevan…"
- [history:AUD-18] Purchase of Residential and Nursing Care Provision, Reasonable Assurance (audit-completed-work-2025-26-q3.pdf, p.1)
- [history:RT-02] council risk theme: high demand for social care (risk-management-strategy-2024-27.pdf, p.12)

**Proposed focus.** For a sample of placement payments, test whether the reasons for the choice of provider are recorded on the case notes and whether higher-value arrangements were approved by the relevant board.  
**Sample source:** `outputs/analytics-full/split-purchases-windows.csv`

### R-9: Key Decision and delegated-authority approvals at the higher bands

**Theme:** Approval of high-value awards at the right level  
**Score:** 8 (High; band Medium - High)

**Risk.** The payment data cannot show whether higher-value contracts were awarded as Key Decisions or by the Executive as the rules require; this risk rests on the approval rules [rule:CPR-04] [rule:CPR-62] [rule:CPR-63].

**Likelihood 2 (Unlikely).** No test in the analytics can see the approval route of an award, so this rule-only risk scores 2 on the approval rules [rule:CPR-04] [rule:CPR-62] [rule:CPR-63].

**Impact 4 (Major; driving column: compliance).** A high-value award made without the Key Decision or Executive approval the rules require [rule:CPR-04] [rule:CPR-63] fits the council's Major compliance descriptor, a high possibility of legal challenge or regulatory intervention [history:scoring_method].

**Evidence.**

- [rule:CPR-04] clause 4.3 (p.3): "Any contract award with a value over £500,000 is a Key Decision of the Council."
- [rule:CPR-05] clause 4.4 (p.3): "Where a Service Director does not have delegated authority to enter into a contract, approval in accordance with Appendix A is required before the contract can …"
- [rule:CPR-62] clause App A row 3 (p.11): "The award of these contracts shall be a Key Decision delegated to the relevant Service Director in consultation with the relevant Portfolio Holder (following re…"
- [rule:CPR-63] clause App A row 4 (p.11): "Contracts with a value in excess of £2.5million shall require Executive approval, which may be given as below. The Executive shall receive quarterly reports det…"
- [history:AUD-01] Contract Letting, Reasonable Assurance (audit-completed-work-2024-25-annual.pdf, p.1)

**Proposed focus.** For a sample of the highest-value contracts, test whether the award decision was taken at the level Appendix A requires and recorded as a Key Decision where required.  
**Sample source:** ``

### R-8: Waivers and exceptions

**Theme:** Waivers of competition and exceptions to the rules  
**Score:** 6 (Moderate; band Moderate)

**Risk.** The payment data cannot show whether competition was waived or an exception applied, nor whether each waiver was approved in advance, documented and reported; this risk rests on the waiver and exception rules [rule:CPR-21] [rule:CPR-22] [rule:CPR-28].

**Likelihood 2 (Unlikely).** No test in the analytics can see a waiver, so this rule-only risk scores 2 on the waiver rules [rule:CPR-21] [rule:CPR-22] [rule:CPR-26].

**Impact 3 (Medium; driving column: compliance).** A waiver granted without the advance approval and record the rules require [rule:CPR-22] [rule:CPR-28] fits the council's Medium compliance descriptor, a reasonable possibility of successful legal challenge or regulatory interest [history:scoring_method], scored by the impact_scale score field [history:D-01].

**Evidence.**

- [rule:CPR-21] clause 7.2 (p.6): "Subject to 7.4 the requirement for the Council to conduct a competitive purchasing process, contracts with a value of more than £24,999.99, may be excepted or w…"
- [rule:CPR-22] clause 7.3 (p.6): "Only the Monitoring Officer and/or the S.151 Officer may grant a waiver or an exception to these Rules, subject to exception values and delegation thresholds de…"
- [rule:CPR-26] clause 7.5.1 (p.6): "be fully documented;"
- [rule:CPR-27] clause 7.5.2 (p.6): "for any contract where the requirement to hold a competitive process is not excluded by the Procurement Legislation, be subject to a written exception report to…"
- [rule:CPR-28] clause 7.5.3 (p.7): "be subject to approval by the S.151 Officer who shall record they have considered the reasons for the waiver and that they are satisfied that the circumstances …"

**Proposed focus.** Obtain the waiver and exception log and test a sample for advance approval, documented reasons and reporting to the relevant board.  
**Sample source:** ``


## Limitations and data gaps

- Statutory thresholds are null: threshold_goods_services, threshold_works_concession, threshold_light_touch and threshold_relevant are not supplied in rules.json, so the tiers at the statutory Threshold were not tested in threshold clustering or split purchases. They stay null until the auditor supplies them with a source; rules that depend on them (for example CPR-11, CPR-14, CPR-31, CPR-58, CPR-60, CPR-61, CPR-67, CPR-68, CPR-75) are untested.
- Skipped test: threshold_clustering at the statutory Threshold (null parameter).
- Skipped test: split_purchases at the statutory Threshold (null parameter).
- R-8 (waivers and exceptions) and R-9 (Key Decision and delegated-authority approvals) are rule-only: the payment data cannot show a waiver or an approval route, so likelihood is set at 2 by the rubric, not by evidence.
- R-10 (grants) is scored 3 because the grant count is a population above the lowest quote threshold, not a test of award compliance; no rule in rules.json addresses grants directly (clause 1.6.2, which counts funding or a grant as a contract, was excluded as a definition).
- R-6 (duplicate payments): most groups are placement payments, where identical repeated amounts can be regular charges; the financial impact uses the script's potential excess, which is an upper bound, not a confirmed loss.
- The spend data covers 3 months; annualised estimates are estimates and are never used for scoring.
- Payments to suppliers published as 'Redacted' (2,015 rows) are excluded from every supplier-level test.
- The contracts data is a Contracts Finder notice export, not the council's register: Contracts Finder carries only awards above its publication threshold; it is a notice export, not a register. A missing notice is a prompt to check, never evidence.
- No repeat-finding uplift was applied: no audit on a procurement theme recorded an adverse opinion; the adverse opinions in history.json are on schools and on personal budgets (direct payments), which are not the same activity as any risk here.
- The council's documents disagree on the Corporate Risk Register trigger (D-03), on Medium impact's number (D-01) and on overlapping financial bands (D-04); impact scores use the impact_scale score field, and the register marks both CRR readings.
- History gaps: the corporate and strategic risk registers, the planned audits appendix, agreed-action status and audit scope detail are not available, so risks cannot be aligned to the council's own register or to open audit actions.

## Auditor decisions

None recorded yet. For each risk, put **approve** (in scope as rated), **amend** (say what to change and why) or **reject** (out of scope, say why) in `outputs/auditor-comments.md`. The risk-assessor applies the decisions on its next run and marks the register as a revision.
