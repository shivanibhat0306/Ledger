# Audit program

*Generated 2026-12-13 by `build_pack.py` from `audit-plan.json`, `risk-register.md` (revision 3), `auditor-comments.md` by Shivani Bhat dated 2026-12-13, `rules.json` and `analytics.json`. Status: DRAFT for challenge, QA review and auditor sign-off.*

**Indicators, not findings.** Every test below checks a control against a pattern in public data. Nothing here asserts wrongdoing by the council, a department, an officer or a supplier.

8 risks in scope, 19 controls, 22 tests, 263 sampled transactions. Samples are drawn by the builder from `analytics-full/` by the recipe stated under each test, and every transaction is listed with its workbook row.


## R-2: Splitting to avoid a threshold [12 (High; Medium - High)]

**Audit objective.** Obtain assurance that requirements are not split into smaller purchases, and that where a series of payments to one supplier forms one requirement the procurement route for the combined value was followed.

**C-2.1. Expected control.** Each requirement is valued as a whole and is not split or disaggregated to avoid the Rules [rule:CPR-13]; the combined value sets the procurement route. [CPR-13, metric:$.tests.split_purchases.headline_general_procurement_windows]

**T-2.1. Test.** For each sampled window obtain the purchase orders and invoices for the largest payments drawn. Compare the goods or services, dates and ordering officer with the anti-splitting rule [rule:CPR-13] to judge whether the payments were one requirement. Pass: the payments are separate requirements, or the combined value was used to choose the procurement route. [CPR-13, metric:$.tests.split_purchases.headline_general_procurement_windows]  
**Evidence to inspect:** Purchase orders, invoices, requisition records and the procurement route record for the requirement  
**Sample:** 10 items from `split-purchases-windows.csv`, where dominant_tag = general_procurement, largest window_total first, largest 3 payments per item, one item per supplier_norm; 30 transactions

| # | Row ID | Date | Supplier | Amount | Service |
|---|---|---|---|---|---|
| 1 | `Over500_2026_P02_-_published.xlsx:709` | 2026-05-05 | VolkerHighways Ltd | £311,353.42 | Environment |
| 1 | `Over500_2026_P02_-_published.xlsx:711` | 2026-05-26 | VolkerHighways Ltd | £200,305.25 | Environment |
| 1 | `Over500_2026_P02_-_published.xlsx:702` | 2026-05-13 | VolkerHighways Ltd | £195,844.36 | Environment |
| 2 | `Over500_2026_P02_-_published.xlsx:473` | 2026-05-27 | SoftwareONE UK Ltd | £375,697.68 | Transformation, Customer & ICT |
| 2 | `Over500_2026_P02_-_published.xlsx:474` | 2026-05-27 | SoftwareONE UK Ltd | £85,871.04 | Transformation, Customer & ICT |
| 2 | `Over500_2026_P02_-_published.xlsx:653` | 2026-05-27 | SoftwareONE UK Ltd | £59,650.56 | Transformation, Customer & ICT |
| 3 | `Over500_2026_P03_-_published.xlsx:13` | 2026-06-01 | The Better Group Ltd | £24,088.98 | Children's Social Care |
| 3 | `Over500_2026_P03_-_published.xlsx:2397` | 2026-06-01 | The Better Group Ltd | £22,361.26 | Adult Social Care |
| 3 | `Over500_2026_P02_-_published.xlsx:9` | 2026-05-28 | The Better Group Ltd | £20,457.43 | Adult Social Care |
| 4 | `Over500_2026_P04_-_published.xlsx:450` | 2026-07-08 | WEAVAWAY TRAVEL LTD | £9,615.23 | Education & SEND |
| 4 | `Over500_2026_P04_-_published.xlsx:452` | 2026-07-08 | WEAVAWAY TRAVEL LTD | £9,483.38 | Education & SEND |
| 4 | `Over500_2026_P04_-_published.xlsx:183` | 2026-07-08 | WEAVAWAY TRAVEL LTD | £8,226.54 | Education & SEND |
| 5 | `Over500_2026_P02_-_published.xlsx:284` | 2026-05-28 | FD TRAVELS LIMITED T/A SCHOOL EXPRESS | £3,120.00 | Education & SEND |
| 5 | `Over500_2026_P02_-_published.xlsx:424` | 2026-05-28 | FD TRAVELS LIMITED T/A SCHOOL EXPRESS | £2,940.00 | Education & SEND |
| 5 | `Over500_2026_P02_-_published.xlsx:427` | 2026-05-28 | FD TRAVELS LIMITED T/A SCHOOL EXPRESS | £2,925.00 | Education & SEND |
| 6 | `Over500_2026_P04_-_published.xlsx:735` | 2026-07-13 | Roadside Technologies Ltd | £21,000.00 | Environment |
| 6 | `Over500_2026_P04_-_published.xlsx:733` | 2026-07-13 | Roadside Technologies Ltd | £11,188.22 | Environment |
| 6 | `Over500_2026_P04_-_published.xlsx:1287` | 2026-07-13 | Roadside Technologies Ltd | £10,298.22 | Environment |
| 7 | `Over500_2026_P03_-_published.xlsx:269` | 2026-06-12 | Newbury & District Ltd | £14,852.00 | Environment |
| 7 | `Over500_2026_P03_-_published.xlsx:268` | 2026-06-01 | Newbury & District Ltd | £13,826.61 | Environment |
| 7 | `Over500_2026_P02_-_published.xlsx:440` | 2026-05-19 | Newbury & District Ltd | £12,907.01 | Environment |
| 8 | `Over500_2026_P02_-_published.xlsx:404` | 2026-05-26 | BROADWAY CARS | £4,015.38 | Education & SEND |
| 8 | `Over500_2026_P02_-_published.xlsx:412` | 2026-05-27 | BROADWAY CARS | £3,900.00 | Education & SEND |
| 8 | `Over500_2026_P02_-_published.xlsx:416` | 2026-05-27 | BROADWAY CARS | £3,900.00 | Education & SEND |
| 9 | `Over500_2026_P03_-_published.xlsx:440` | 2026-06-16 | Elior UK PLC | £23,516.69 | Adult Social Care |
| 9 | `Over500_2026_P03_-_published.xlsx:433` | 2026-06-17 | Elior UK PLC | £18,592.30 | Adult Social Care |
| 9 | `Over500_2026_P04_-_published.xlsx:983` | 2026-07-15 | Elior UK PLC | £18,219.82 | Adult Social Care |
| 10 | `Over500_2026_P03_-_published.xlsx:649` | 2026-06-18 | Triple Value Impact | £24,244.00 | Chief Executive |
| 10 | `Over500_2026_P03_-_published.xlsx:641` | 2026-06-17 | Triple Value Impact | £13,275.00 | Chief Executive |
| 10 | `Over500_2026_P03_-_published.xlsx:2393` | 2026-06-17 | Triple Value Impact | £13,110.00 | Chief Executive |

**C-2.2. Expected control.** Where a combined goods or services requirement reaches the three-quote band, invitations to quote go via the Procurement Portal to at least three sources and a contract notice is published [rule:CPR-65]. [CPR-65, metric:$.tests.split_purchases.by_threshold.T25000.general_procurement.windows]

**T-2.2. Test.** For each sampled window at the three-quote threshold obtain the quote record for the combined requirement. Compare the number of invitations, the use of the Procurement Portal and the contract notice with [rule:CPR-65]. Pass: where the payments are one requirement, at least three invitations to quote were sent via the Portal and a contract notice was published before the order. [CPR-65, metric:$.tests.split_purchases.by_threshold.T25000.general_procurement.windows]  
**Evidence to inspect:** Procurement Portal quote record, contract notice, award decision  
**Sample:** 10 items from `split-purchases-windows.csv`, where dominant_tag = general_procurement, threshold = 25000, largest window_total first, largest 3 payments per item, excluding suppliers and rows already drawn in T-2.1; 30 transactions

| # | Row ID | Date | Supplier | Amount | Service |
|---|---|---|---|---|---|
| 1 | `Over500_2026_P03_-_published.xlsx:2132` | 2026-06-09 | PAYPOINT MOBILE & ONLINE | £15,451.51 | Environment |
| 1 | `Over500_2026_P03_-_published.xlsx:2131` | 2026-06-09 | PAYPOINT MOBILE & ONLINE | £14,706.08 | Environment |
| 1 | `Over500_2026_P03_-_published.xlsx:2139` | 2026-06-09 | PAYPOINT MOBILE & ONLINE | £14,227.57 | Environment |
| 2 | `Over500_2026_P03_-_published.xlsx:248` | 2026-06-17 | SOUTHERN COACH LINES LTD | £7,058.87 | Education & SEND |
| 2 | `Over500_2026_P03_-_published.xlsx:175` | 2026-06-16 | SOUTHERN COACH LINES LTD | £6,754.78 | Education & SEND |
| 2 | `Over500_2026_P03_-_published.xlsx:339` | 2026-06-17 | SOUTHERN COACH LINES LTD | £6,657.26 | Education & SEND |
| 3 | `Over500_2026_P02_-_published.xlsx:2192` | 2026-05-21 | ARDENT | £11,692.50 | Environment |
| 3 | `Over500_2026_P03_-_published.xlsx:696` | 2026-06-16 | ARDENT | £11,188.00 | Environment |
| 3 | `Over500_2026_P02_-_published.xlsx:2189` | 2026-05-20 | ARDENT | £9,343.75 | Environment |
| 4 | `Over500_2026_P03_-_published.xlsx:667` | 2026-06-09 | Home Front Ltd | £17,160.76 | Community Services |
| 4 | `Over500_2026_P03_-_published.xlsx:697` | 2026-06-25 | Home Front Ltd | £17,160.76 | Community Services |
| 4 | `Over500_2026_P03_-_published.xlsx:679` | 2026-06-25 | Home Front Ltd | £15,875.26 | Community Services |
| 5 | `Over500_2026_P03_-_published.xlsx:208` | 2026-06-03 | Sikandar Hayat t/a Prompt Cars | £17,607.50 | Education & SEND |
| 5 | `Over500_2026_P03_-_published.xlsx:162` | 2026-06-03 | Sikandar Hayat t/a Prompt Cars | £9,944.00 | Education & SEND |
| 5 | `Over500_2026_P03_-_published.xlsx:254` | 2026-06-04 | Sikandar Hayat t/a Prompt Cars | £2,520.00 | Education & SEND |
| 6 | `Over500_2026_P04_-_published.xlsx:227` | 2026-07-22 | COMPASS EXECUTIVE CARS (UK) LTD | £4,455.00 | Education & SEND |
| 6 | `Over500_2026_P04_-_published.xlsx:478` | 2026-07-21 | COMPASS EXECUTIVE CARS (UK) LTD | £3,885.00 | Education & SEND |
| 6 | `Over500_2026_P04_-_published.xlsx:235` | 2026-07-15 | COMPASS EXECUTIVE CARS (UK) LTD | £3,654.00 | Education & SEND |
| 7 | `Over500_2026_P02_-_published.xlsx:747` | 2026-05-18 | SUMMIT CONTRACTORS BUILD LTD | £18,425.00 | Development & Housing |
| 7 | `Over500_2026_P03_-_published.xlsx:735` | 2026-06-08 | SUMMIT CONTRACTORS BUILD LTD | £16,128.59 | Development & Housing |
| 7 | `Over500_2026_P03_-_published.xlsx:736` | 2026-06-11 | SUMMIT CONTRACTORS BUILD LTD | £6,817.50 | Development & Housing |
| 8 | `Over500_2026_P03_-_published.xlsx:688` | 2026-06-01 | R&A Haines Building Contractors | £20,332.89 | Development & Housing |
| 8 | `Over500_2026_P03_-_published.xlsx:733` | 2026-06-01 | R&A Haines Building Contractors | £9,666.85 | Development & Housing |
| 8 | `Over500_2026_P02_-_published.xlsx:743` | 2026-05-12 | R&A Haines Building Contractors | £6,063.14 | Development & Housing |
| 9 | `Over500_2026_P02_-_published.xlsx:677` | 2026-05-01 | Bolinda UK Ltd | £12,000.00 | Community Services |
| 9 | `Over500_2026_P02_-_published.xlsx:679` | 2026-05-05 | Bolinda UK Ltd | £10,500.00 | Community Services |
| 9 | `Over500_2026_P02_-_published.xlsx:678` | 2026-05-01 | Bolinda UK Ltd | £8,000.00 | Community Services |
| 10 | `Over500_2026_P03_-_published.xlsx:742` | 2026-06-30 | R&A Haines Building Contractors | £18,707.55 | Development & Housing |
| 10 | `Over500_2026_P03_-_published.xlsx:740` | 2026-06-30 | R&A Haines Building Contractors | £16,600.00 | Development & Housing |
| 10 | `Over500_2026_P04_-_published.xlsx:833` | 2026-07-22 | R&A Haines Building Contractors | £7,942.07 | Development & Housing |


## R-5: Spend over the awarded value [12 (High; Medium - High)]

**Audit objective.** Obtain assurance that spend with a contracted supplier stays within the awarded value, or that any variation or extension behind higher spend was approved before the spend as the Rules require.

**C-5.1. Expected control.** A variation of the scope of an existing contract has prior written approval at the level the Rules set [rule:CPR-73] before spend exceeds the awarded value. [CPR-73, metric:$.tests.spend_vs_award.flagged] Owner: Monitoring Officer and S151 Officer (below the Threshold); relevant board (greater than the Threshold).

**T-5.1. Test.** For each sampled supplier obtain the contract file, the awarded value and the cumulative payments to date, and inspect the largest payments drawn. Compare the spend with the awarded value and any variation approval with [rule:CPR-73]. Pass: cumulative spend is within the awarded value, or a variation was approved in writing at the required level before the spend exceeded it. [CPR-73, metric:$.tests.spend_vs_award.flagged]  
**Evidence to inspect:** Signed contract, contract award report, variation approvals, supplier payment ledger  
**Sample:** 8 items from `spend-vs-award.csv`, where flagged = True, largest ratio first, 3 payments per supplier, (only 8 available); 16 transactions

| # | Row ID | Date | Supplier | Amount | Service |
|---|---|---|---|---|---|
| 1 | `Over500_2026_P04_-_published.xlsx:905` | 2026-07-22 | NEC SOFTWARE SOLUTIONS UK LIMITED | £129,125.00 | Finance, Property & Procurement |
| 1 | `Over500_2026_P04_-_published.xlsx:492` | 2026-07-22 | NEC SOFTWARE SOLUTIONS UK LIMITED | £91,629.15 | Finance, Property & Procurement |
| 1 | `Over500_2026_P04_-_published.xlsx:487` | 2026-07-22 | NEC SOFTWARE SOLUTIONS UK LIMITED | £52,054.00 | Finance, Property & Procurement |
| 2 | `Over500_2026_P03_-_published.xlsx:396` | 2026-06-10 | BookingLab Limited | £24,000.00 | Transformation, Customer & ICT |
| 3 | `Over500_2026_P03_-_published.xlsx:384` | 2026-06-04 | Exacom Systems Ltd | £12,105.85 | Development & Housing |
| 4 | `Over500_2026_P04_-_published.xlsx:1276` | 2026-07-22 | WCL UK Ltd (Trading as Everything ICT) | £102,882.78 | Education & SEND |
| 5 | `Over500_2026_P03_-_published.xlsx:276` | 2026-06-30 | SMS-Environmental Ltd | £2,070.00 | Adult Social Care |
| 5 | `Over500_2026_P04_-_published.xlsx:365` | 2026-07-09 | SMS-Environmental Ltd | £1,335.60 | Adult Social Care |
| 5 | `Over500_2026_P03_-_published.xlsx:29` | 2026-06-22 | SMS-Environmental Ltd | £1,175.00 | Adult Social Care |
| 6 | `Over500_2026_P02_-_published.xlsx:460` | 2026-05-20 | Softcat Ltd | £8,979.02 | Education & SEND |
| 6 | `Over500_2026_P03_-_published.xlsx:375` | 2026-06-17 | Softcat Ltd | £2,025.98 | Transformation, Customer & ICT |
| 7 | `Over500_2026_P03_-_published.xlsx:371` | 2026-06-08 | IDOX SOFTWARE LTD | £48,579.20 | Community Services |
| 7 | `Over500_2026_P02_-_published.xlsx:462` | 2026-05-20 | IDOX SOFTWARE LTD | £2,647.21 | Development & Housing |
| 8 | `Over500_2026_P03_-_published.xlsx:2130` | 2026-06-09 | TWO SAINTS LTD | £38,775.00 | Development & Housing |
| 8 | `Over500_2026_P04_-_published.xlsx:3181` | 2026-07-22 | TWO SAINTS LTD | £38,775.00 | Development & Housing |
| 8 | `Over500_2026_P02_-_published.xlsx:2160` | 2026-05-12 | TWO SAINTS LTD | £27,147.69 | Development & Housing |

**C-5.2. Expected control.** An extension to an existing contract is approved by the S151 Officer [rule:CPR-72] before payments continue beyond the original term or value. [CPR-72, metric:$.tests.spend_vs_award.flagged] Owner: S151 Officer.

**T-5.2. Test.** For each supplier drawn in T-5.1 whose contract term has ended or been exceeded, obtain the extension record. Compare the approval and its date with [rule:CPR-72]. Pass: an extension approved by the S151 Officer exists and pre-dates the payments made after the original term. [CPR-72, metric:$.tests.spend_vs_award.flagged]  
**Evidence to inspect:** Extension approval record, contract file, contracts register entry  
**Sample:** Document test on the contracts of the suppliers already drawn in T-5.1; no separate transaction sample, so the same payments are not requested twice.


## R-9: Key Decision and delegated-authority approvals at the higher bands [12 (High; Medium - High)]

**Audit objective.** Obtain assurance that higher-value contracts were awarded at the decision level the Rules require, as Key Decisions or by the Executive.

**C-9.1. Expected control.** A contract award above the Key Decision value is taken as a Key Decision [rule:CPR-04]: within the Key Decision band by the relevant Service Director in consultation with the Portfolio Holder, on the recommendation of the relevant Executive Director, the S151 Officer and the Monitoring Officer, with the relevant board approving the written award report [rule:CPR-62], and with approval under Appendix A where delegation is lacking [rule:CPR-05]. Every contract is entered under a decision of the Council, the Executive or within the Scheme of Delegation [rule:CPR-02]. [CPR-04, CPR-62, CPR-05, CPR-02, metric:$.tests.high_value_suppliers.suppliers, metric:$.tests.split_purchases.by_threshold.T500000.general_procurement.windows] Owner: relevant Service Director in consultation with the relevant Portfolio Holder (Key Decision; following recommendation by the relevant Executive Director, S151 officer and Monitoring Officer); relevant board.

**T-9.1. Test.** For each sampled supplier whose annualised spend estimate falls in the Key Decision band obtain the award decision record, the written award report and the contract value from the award file (the estimate only selects the sample). Compare the decision maker, the recommendations, the Key Decision record and the board approval with [rule:CPR-04] and [rule:CPR-62]. Check that the decision record shows the contract was entered under a decision of the Council, the Executive or within the Scheme of Delegation [rule:CPR-02]. Pass: the award was taken as a recorded Key Decision by the required decision maker on the required recommendations, the relevant board approved the written award report, and the decision record shows the contract was entered under a decision of the Council, the Executive or within the Scheme of Delegation [rule:CPR-02]. Some suppliers may also be drawn under R-1, R-2, R-3, R-4 or R-5; this test asks for the award decision record, a different document, so payments are not excluded. [CPR-04, CPR-62, CPR-02, metric:$.tests.high_value_suppliers.suppliers, metric:$.tests.split_purchases.by_threshold.T500000.general_procurement.windows]  
**Evidence to inspect:** Key Decision record, Forward Plan entry, delegated decision record, contract award report  
**Sample:** 10 items from `high-value-suppliers.csv`, where dominant_tag = general_procurement, annualised_estimate ≥ 500000, annualised_estimate ≤ 2500000, largest annualised_estimate first, 2 payments per supplier; 20 transactions

| # | Row ID | Date | Supplier | Amount | Service |
|---|---|---|---|---|---|
| 1 | `Over500_2026_P02_-_published.xlsx:473` | 2026-05-27 | SoftwareONE UK Ltd | £375,697.68 | Transformation, Customer & ICT |
| 1 | `Over500_2026_P02_-_published.xlsx:474` | 2026-05-27 | SoftwareONE UK Ltd | £85,871.04 | Transformation, Customer & ICT |
| 2 | `Over500_2026_P02_-_published.xlsx:2200` | 2026-05-13 | Livity Life Ltd | £135,591.03 | Finance, Property & Procurement |
| 2 | `Over500_2026_P03_-_published.xlsx:3087` | 2026-06-17 | Livity Life Ltd | £127,886.78 | Finance, Property & Procurement |
| 3 | `Over500_2026_P02_-_published.xlsx:437` | 2026-05-20 | Newbury & District Ltd | £60,797.19 | Environment |
| 3 | `Over500_2026_P03_-_published.xlsx:267` | 2026-06-01 | Newbury & District Ltd | £59,626.76 | Environment |
| 4 | `Over500_2026_P04_-_published.xlsx:905` | 2026-07-22 | NEC SOFTWARE SOLUTIONS UK LIMITED | £129,125.00 | Finance, Property & Procurement |
| 4 | `Over500_2026_P04_-_published.xlsx:492` | 2026-07-22 | NEC SOFTWARE SOLUTIONS UK LIMITED | £91,629.15 | Finance, Property & Procurement |
| 5 | `Over500_2026_P03_-_published.xlsx:2130` | 2026-06-09 | TWO SAINTS LTD | £38,775.00 | Development & Housing |
| 5 | `Over500_2026_P04_-_published.xlsx:3181` | 2026-07-22 | TWO SAINTS LTD | £38,775.00 | Development & Housing |
| 6 | `Over500_2026_P03_-_published.xlsx:183` | 2026-06-03 | Sikandar Hayat t/a Prompt Cars | £73,296.50 | Education & SEND |
| 6 | `Over500_2026_P03_-_published.xlsx:203` | 2026-06-03 | Sikandar Hayat t/a Prompt Cars | £26,085.00 | Education & SEND |
| 7 | `Over500_2026_P04_-_published.xlsx:450` | 2026-07-08 | WEAVAWAY TRAVEL LTD | £9,615.23 | Education & SEND |
| 7 | `Over500_2026_P04_-_published.xlsx:452` | 2026-07-08 | WEAVAWAY TRAVEL LTD | £9,483.38 | Education & SEND |
| 8 | `Over500_2026_P04_-_published.xlsx:321` | 2026-07-14 | FD TRAVELS LIMITED T/A SCHOOL EXPRESS | £4,074.00 | Education & SEND |
| 8 | `Over500_2026_P04_-_published.xlsx:266` | 2026-07-14 | FD TRAVELS LIMITED T/A SCHOOL EXPRESS | £4,018.00 | Education & SEND |
| 9 | `Over500_2026_P02_-_published.xlsx:530` | 2026-05-27 | Elior UK PLC | £23,694.03 | Adult Social Care |
| 9 | `Over500_2026_P03_-_published.xlsx:440` | 2026-06-16 | Elior UK PLC | £23,516.69 | Adult Social Care |
| 10 | `Over500_2026_P04_-_published.xlsx:589` | 2026-07-16 | BBOWT | £118,027.50 | Environment |
| 10 | `Over500_2026_P04_-_published.xlsx:623` | 2026-07-16 | BBOWT | £25,000.00 | Environment |

**T-9.3. Test.** For each sampled general procurement window whose combined payments to one supplier exceed the Key Decision value obtain the purchase orders for the largest payments drawn and the award decision record for the requirement. Compare the requirement and its decision route with [rule:CPR-04] and [rule:CPR-62]. Pass: the payments fall under a contract awarded as a recorded Key Decision by the required decision maker, or they are separate requirements each approved at its own level. Windows also drawn in T-2.1 are deliberately kept, because this test asks for the Key Decision record, a different document from the procurement route record. A supplier also drawn in T-9.1 is kept: one award decision record answers both tests, so it is requested once. [CPR-04, CPR-62, metric:$.tests.split_purchases.by_threshold.T500000.general_procurement.windows]  
**Evidence to inspect:** Purchase orders, Key Decision record, Forward Plan entry, contract award report  
**Sample:** 4 items from `split-purchases-windows.csv`, where dominant_tag = general_procurement, threshold = 500000, largest window_total first, largest 3 payments per item, (only 4 available); 12 transactions

| # | Row ID | Date | Supplier | Amount | Service |
|---|---|---|---|---|---|
| 1 | `Over500_2026_P02_-_published.xlsx:709` | 2026-05-05 | VolkerHighways Ltd | £311,353.42 | Environment |
| 1 | `Over500_2026_P02_-_published.xlsx:711` | 2026-05-26 | VolkerHighways Ltd | £200,305.25 | Environment |
| 1 | `Over500_2026_P02_-_published.xlsx:702` | 2026-05-13 | VolkerHighways Ltd | £195,844.36 | Environment |
| 2 | `Over500_2026_P03_-_published.xlsx:684` | 2026-06-22 | VolkerHighways Ltd | £366,872.38 | Environment |
| 2 | `Over500_2026_P03_-_published.xlsx:699` | 2026-06-08 | VolkerHighways Ltd | £329,988.88 | Environment |
| 2 | `Over500_2026_P03_-_published.xlsx:701` | 2026-06-09 | VolkerHighways Ltd | £307,338.45 | Environment |
| 3 | `Over500_2026_P04_-_published.xlsx:619` | 2026-07-15 | VolkerHighways Ltd | £195,182.14 | Environment |
| 3 | `Over500_2026_P04_-_published.xlsx:795` | 2026-07-14 | VolkerHighways Ltd | £161,847.24 | Environment |
| 3 | `Over500_2026_P04_-_published.xlsx:3308` | 2026-07-15 | VolkerHighways Ltd | £101,925.86 | Environment |
| 4 | `Over500_2026_P02_-_published.xlsx:473` | 2026-05-27 | SoftwareONE UK Ltd | £375,697.68 | Transformation, Customer & ICT |
| 4 | `Over500_2026_P02_-_published.xlsx:474` | 2026-05-27 | SoftwareONE UK Ltd | £85,871.04 | Transformation, Customer & ICT |
| 4 | `Over500_2026_P02_-_published.xlsx:653` | 2026-05-27 | SoftwareONE UK Ltd | £59,650.56 | Transformation, Customer & ICT |

**C-9.2. Expected control.** A contract in the highest value band is approved by the Executive and reported to it quarterly [rule:CPR-63]. [CPR-63, metric:$.tests.high_value_suppliers.suppliers] Owner: Executive.

**T-9.2. Test.** For each sampled supplier whose annualised spend estimate reaches the Executive approval band obtain the Executive decision, the quarterly report and the contract value from the award file (the estimate only selects the sample). Compare them with [rule:CPR-63]. Pass: the Executive approved the award and it was reported to the Executive. Payments drawn under other risks are not excluded, because this test asks for the Executive decision, a different document. [CPR-63, metric:$.tests.high_value_suppliers.suppliers, metric:$.tests.split_purchases.by_threshold.T500000.general_procurement.windows]  
**Evidence to inspect:** Executive decision record and minutes, quarterly report to the Executive  
**Sample:** 3 items from `high-value-suppliers.csv`, where dominant_tag = general_procurement, annualised_estimate ≥ 2500000, largest annualised_estimate first, 2 payments per supplier, (only 3 available); 6 transactions

| # | Row ID | Date | Supplier | Amount | Service |
|---|---|---|---|---|---|
| 1 | `Over500_2026_P04_-_published.xlsx:793` | 2026-07-13 | VolkerHighways Ltd | £998,987.64 | Environment |
| 1 | `Over500_2026_P04_-_published.xlsx:603` | 2026-07-28 | VolkerHighways Ltd | £855,750.25 | Environment |
| 2 | `Over500_2026_P02_-_published.xlsx:2196` | 2026-05-27 | VEOLIA ES WEST BERKSHIRE LTD (CHAPS ONLY) | £2,201,856.40 | Environment |
| 2 | `Over500_2026_P03_-_published.xlsx:2146` | 2026-06-29 | VEOLIA ES WEST BERKSHIRE LTD (CHAPS ONLY) | £2,180,425.32 | Environment |
| 3 | `Over500_2026_P03_-_published.xlsx:2144` | 2026-06-25 | Millbrook Healthcare Limited | £1,141,918.00 | Finance, Property & Procurement |
| 3 | `Over500_2026_P03_-_published.xlsx:2216` | 2026-06-03 | Millbrook Healthcare Limited | £1,141,918.00 | Finance, Property & Procurement |

**C-9.3. Expected control.** A works, concession or light touch contract above the Key Decision value is let by a full competitive tender with at least five written tenders sought via the Procurement Portal, whichever side of the statutory Threshold it falls [rule:CPR-67] [rule:CPR-68]. [CPR-67, CPR-68, metric:$.tests.split_purchases.by_threshold.T500000.general_procurement.windows]

**T-9.4. Test.** For each supplier or window drawn in T-9.1 and T-9.3 whose contract is for works, a concession or light touch services, obtain the tender record. Compare the number of written tenders sought and the use of the Procurement Portal with [rule:CPR-67] and [rule:CPR-68]. Pass: a full competitive tender was run and at least five written tenders were sought via the Portal before the award. [CPR-67, CPR-68, metric:$.tests.split_purchases.by_threshold.T500000.general_procurement.windows]  
**Evidence to inspect:** Procurement Portal tender record, tender opening record, contract award report  
**Sample:** Document test on the tender records of the suppliers and windows already drawn in T-9.1 and T-9.3; the contract type and tender record are not in the public data, so there is no separate transaction sample.


## R-1: Quotes and tenders at the thresholds [9 (High; Medium - High)]

**Audit objective.** Obtain assurance that purchases near a quotation or tender threshold were quoted, tendered and published as the Rules require for the value of the whole requirement.

**C-1.1. Expected control.** For a requirement in the lowest quote band at least one quote is sought from an appropriate source [rule:CPR-64]. [CPR-64, metric:$.tests.threshold_clustering.by_threshold.T1000.below_count]

**T-1.1. Test.** For each sampled payment just below the one-quote threshold obtain the purchase order and the related orders with the same supplier. Compare the value of the whole requirement and the quote record with [rule:CPR-64]. Pass: the whole requirement is below the band, or at least one quote was obtained before the order. [CPR-64, metric:$.tests.threshold_clustering.by_threshold.T1000.below_count]  
**Evidence to inspect:** Purchase order, quote record, invoice  
**Sample:** 10 items from `threshold-clustering.csv`, where tag = general_procurement, threshold = 1000, largest Net amount first, one item per supplier_norm, excluding suppliers and rows already drawn in T-2.1, T-2.2; 10 transactions

| # | Row ID | Date | Supplier | Amount | Service |
|---|---|---|---|---|---|
| 1 | `Over500_2026_P02_-_published.xlsx:34` | 2026-05-08 | BERKSHIRE MECHANICAL SERVICES | £1,000.00 | Development & Housing |
| 2 | `Over500_2026_P02_-_published.xlsx:449` | 2026-05-27 | PREPAID FINANCIAL SERVICES | £1,000.00 | Development & Housing |
| 3 | `Over500_2026_P02_-_published.xlsx:538` | 2026-05-13 | Becky Turner | £1,000.00 | Adult Social Care |
| 4 | `Over500_2026_P02_-_published.xlsx:662` | 2026-05-06 | H F Limited | £1,000.00 | Finance, Property & Procurement |
| 5 | `Over500_2026_P03_-_published.xlsx:651` | 2026-06-15 | MOTOFIX ACCIDENT REPAIR CENTRE LTD | £1,000.00 | Finance, Property & Procurement |
| 6 | `Over500_2026_P04_-_published.xlsx:535` | 2026-07-16 | BCJD Ltd | £1,000.00 | Adult Social Care |
| 7 | `Over500_2026_P04_-_published.xlsx:613` | 2026-07-16 | ALAN FULLER | £1,000.00 | Community Services |
| 8 | `Over500_2026_P02_-_published.xlsx:341` | 2026-05-01 | Go Green Taxis Ltd | £995.95 | Education & SEND |
| 9 | `Over500_2026_P03_-_published.xlsx:17` | 2026-06-30 | PHF Training | £995.00 | Community Services |
| 10 | `Over500_2026_P03_-_published.xlsx:831` | 2026-06-15 | PRESTIGE NETWORK | £993.48 | Children's Social Care |

**C-1.2. Expected control.** Every invitation to tender for a goods or services contract above the tender-publication threshold is published [rule:CPR-07]. [CPR-07, metric:$.tests.threshold_clustering.by_threshold.T5000.below_count]

**T-1.2. Test.** For each sampled payment just below the tender-publication threshold obtain the purchase order and the contract value of the whole requirement. Compare the value and any published invitation to tender with [rule:CPR-07]. Pass: the whole requirement is below the publication threshold, or the invitation to tender was published. [CPR-07, metric:$.tests.threshold_clustering.by_threshold.T5000.below_count]  
**Evidence to inspect:** Purchase order, quote or tender record, published invitation to tender  
**Sample:** 10 items from `threshold-clustering.csv`, where tag = general_procurement, threshold = 5000, largest Net amount first, one item per supplier_norm, excluding suppliers and rows already drawn in T-2.1, T-2.2; 10 transactions

| # | Row ID | Date | Supplier | Amount | Service |
|---|---|---|---|---|---|
| 1 | `Over500_2026_P03_-_published.xlsx:652` | 2026-06-02 | Zurich | £5,000.00 | Finance, Property & Procurement |
| 2 | `Over500_2026_P04_-_published.xlsx:633` | 2026-07-31 | GREENHAM TRUST LTD | £5,000.00 | Community Services |
| 3 | `Over500_2026_P02_-_published.xlsx:465` | 2026-05-29 | CIVICA  UK LTD | £4,995.00 | Development & Housing |
| 4 | `Over500_2026_P04_-_published.xlsx:551` | 2026-07-01 | Helen Redding Education Consultancy Ltd | £4,987.50 | Education & SEND |
| 5 | `Over500_2026_P04_-_published.xlsx:1302` | 2026-07-22 | SCBS LTD | £4,979.43 | Development & Housing |
| 6 | `Over500_2026_P04_-_published.xlsx:713` | 2026-07-29 | RH Environmental Limited | £4,975.00 | Community Services |
| 7 | `Over500_2026_P03_-_published.xlsx:719` | 2026-06-30 | ADF ENVIRONMENTAL LTD | £4,950.00 | Development & Housing |
| 8 | `Over500_2026_P03_-_published.xlsx:698` | 2026-06-03 | WSP UK  LTD | £4,934.60 | Environment |
| 9 | `Over500_2026_P03_-_published.xlsx:459` | 2026-06-25 | LOCAL GOVERNMENT PROPERTY CONSULTANTS (LGPC) | £4,925.00 | Finance, Property & Procurement |
| 10 | `Over500_2026_P04_-_published.xlsx:234` | 2026-07-15 | Mark Dillon t/a Penmar Transport Ltd | £4,920.00 | Education & SEND |

**C-1.3. Expected control.** A requirement at or above the three-quote threshold is quoted via the Procurement Portal to at least three sources with a published contract notice [rule:CPR-65]. [CPR-65, metric:$.tests.threshold_clustering.by_threshold.T25000.below_count]

**T-1.3. Test.** For each sampled payment just below the three-quote threshold obtain the quote record and the value of the whole requirement. Compare the number of quotes, the use of the Procurement Portal and any contract notice with [rule:CPR-64] and [rule:CPR-65]. Pass: the whole requirement is below the three-quote band and a quote exists, or three quotes via the Portal and a published notice exist and pre-date the order. Payments already drawn in T-2.2 are excluded, because that test asks for the same quote record; a supplier also drawn in T-2.1, T-5.1 or T-9.1 is deliberately kept, because those tests ask for a different document (the procurement route record, the variation approval, the award decision record). [CPR-65, CPR-64, metric:$.tests.threshold_clustering.by_threshold.T25000.below_count]  
**Evidence to inspect:** Procurement Portal quote record, purchase order, contract notice  
**Sample:** 6 items from `threshold-clustering.csv`, where tag = general_procurement, threshold = 25000, largest Net amount first, one item per supplier_norm, excluding suppliers and rows already drawn in T-2.2, (only 6 available); 6 transactions

| # | Row ID | Date | Supplier | Amount | Service |
|---|---|---|---|---|---|
| 1 | `Over500_2026_P03_-_published.xlsx:649` | 2026-06-18 | Triple Value Impact | £24,244.00 | Chief Executive |
| 2 | `Over500_2026_P02_-_published.xlsx:560` | 2026-05-12 | DevComms South East Ltd | £24,227.07 | Development & Housing |
| 3 | `Over500_2026_P03_-_published.xlsx:13` | 2026-06-01 | The Better Group Ltd | £24,088.98 | Children's Social Care |
| 4 | `Over500_2026_P03_-_published.xlsx:396` | 2026-06-10 | BookingLab Limited | £24,000.00 | Transformation, Customer & ICT |
| 5 | `Over500_2026_P02_-_published.xlsx:530` | 2026-05-27 | Elior UK PLC | £23,694.03 | Adult Social Care |
| 6 | `Over500_2026_P03_-_published.xlsx:683` | 2026-06-08 | VolkerHighways Ltd | £23,591.22 | Environment |


## R-3: High-value suppliers without evidence of a compliant award [9 (High; Medium - High)]

**Audit objective.** Obtain assurance that suppliers paid above the contract-notice publication threshold were engaged under a compliant, recorded award, using the council's own contracts register rather than the published notices alone.

**C-3.1. Expected control.** A contract at or above the three-quote threshold is let after invitations to quote via the Procurement Portal to at least three sources and a published contract notice [rule:CPR-65], or for works, concession and light touch contracts the equivalent route [rule:CPR-66]. The resulting contract is put in writing in a form approved by the Monitoring Officer [rule:CPR-34]. [CPR-65, CPR-66, CPR-34, metric:$.tests.off_contract.no_exact_match]

**T-3.1. Test.** For each sampled supplier with no exact notice match obtain the award file behind the largest payments drawn. Compare the quotes, the Portal record and the contract notice with [rule:CPR-65] or [rule:CPR-66] for the contract type. Check that the signed contract is in writing in a form approved by the Monitoring Officer [rule:CPR-34]. Pass: a compliant award exists, the signed contract is in the approved form, with the required quotes and a published notice, or an exemption is relied on and carries the prior written approval that [rule:CPR-69] or [rule:CPR-71] requires (tested in T-3.3). [CPR-65, CPR-66, CPR-34, metric:$.tests.off_contract.no_exact_match]  
**Evidence to inspect:** Contract award report, Procurement Portal quote record, contract notice, signed contract  
**Sample:** 10 items from `off-contract.csv`, where dominant_tag = general_procurement, largest total_gbp first, 3 payments per supplier, excluding match_class matching /^exact$/, excluding suppliers and rows already drawn in T-5.1, T-2.1, T-2.2, T-1.1, T-1.2, T-1.3; 26 transactions

| # | Row ID | Date | Supplier | Amount | Service |
|---|---|---|---|---|---|
| 1 | `Over500_2026_P02_-_published.xlsx:2196` | 2026-05-27 | VEOLIA ES WEST BERKSHIRE LTD (CHAPS ONLY) | £2,201,856.40 | Environment |
| 1 | `Over500_2026_P03_-_published.xlsx:2146` | 2026-06-29 | VEOLIA ES WEST BERKSHIRE LTD (CHAPS ONLY) | £2,180,425.32 | Environment |
| 1 | `Over500_2026_P04_-_published.xlsx:3194` | 2026-07-27 | VEOLIA ES WEST BERKSHIRE LTD (CHAPS ONLY) | £1,803,783.32 | Environment |
| 2 | `Over500_2026_P03_-_published.xlsx:2144` | 2026-06-25 | Millbrook Healthcare Limited | £1,141,918.00 | Finance, Property & Procurement |
| 2 | `Over500_2026_P03_-_published.xlsx:2216` | 2026-06-03 | Millbrook Healthcare Limited | £1,141,918.00 | Finance, Property & Procurement |
| 2 | `Over500_2026_P04_-_published.xlsx:3789` | 2026-07-29 | Millbrook Healthcare Limited | £1,141,918.00 | Finance, Property & Procurement |
| 3 | `Over500_2026_P02_-_published.xlsx:2200` | 2026-05-13 | Livity Life Ltd | £135,591.03 | Finance, Property & Procurement |
| 3 | `Over500_2026_P03_-_published.xlsx:3087` | 2026-06-17 | Livity Life Ltd | £127,886.78 | Finance, Property & Procurement |
| 3 | `Over500_2026_P04_-_published.xlsx:3310` | 2026-07-13 | Livity Life Ltd | £50,961.45 | Finance, Property & Procurement |
| 4 | `Over500_2026_P04_-_published.xlsx:589` | 2026-07-16 | BBOWT | £118,027.50 | Environment |
| 4 | `Over500_2026_P04_-_published.xlsx:623` | 2026-07-16 | BBOWT | £25,000.00 | Environment |
| 4 | `Over500_2026_P02_-_published.xlsx:641` | 2026-05-21 | BBOWT | £1,289.93 | Environment |
| 5 | `Over500_2026_P03_-_published.xlsx:2217` | 2026-06-10 | BRACKNELL FOREST BOROUGH CNCL | £130,310.57 | Finance, Property & Procurement |
| 6 | `Over500_2026_P02_-_published.xlsx:738` | 2026-05-20 | ANCHOR PIPEWORK LIMITED | £33,148.00 | Finance, Property & Procurement |
| 6 | `Over500_2026_P03_-_published.xlsx:2406` | 2026-06-18 | ANCHOR PIPEWORK LIMITED | £33,148.00 | Finance, Property & Procurement |
| 6 | `Over500_2026_P02_-_published.xlsx:23` | 2026-05-29 | ANCHOR PIPEWORK LIMITED | £10,111.05 | Adult Social Care |
| 7 | `Over500_2026_P03_-_published.xlsx:479` | 2026-06-29 | KPMG | £76,405.00 | Executive Director - Resources |
| 7 | `Over500_2026_P02_-_published.xlsx:655` | 2026-05-19 | KPMG | £34,250.00 | Finance, Property & Procurement |
| 7 | `Over500_2026_P02_-_published.xlsx:568` | 2026-05-29 | KPMG | £8,500.00 | Executive Director - Resources |
| 8 | `Over500_2026_P03_-_published.xlsx:730` | 2026-06-23 | SCOTTISH & SOUTHERN | £101,258.24 | Environment |
| 8 | `Over500_2026_P04_-_published.xlsx:1282` | 2026-07-03 | SCOTTISH & SOUTHERN | £9,502.74 | Education & SEND |
| 9 | `Over500_2026_P02_-_published.xlsx:478` | 2026-05-20 | Education Software Solutions Limited | £95,536.35 | Transformation, Customer & ICT |
| 9 | `Over500_2026_P02_-_published.xlsx:479` | 2026-05-20 | Education Software Solutions Limited | £14,794.00 | Transformation, Customer & ICT |
| 10 | `Over500_2026_P02_-_published.xlsx:178` | 2026-05-27 | Continental Landscapes Ltd | £67,604.74 | Environment |
| 10 | `Over500_2026_P02_-_published.xlsx:198` | 2026-05-27 | Continental Landscapes Ltd | £12,437.95 | Environment |
| 10 | `Over500_2026_P02_-_published.xlsx:180` | 2026-05-27 | Continental Landscapes Ltd | £12,396.75 | Environment |

**C-3.2. Expected control.** Every contract award is notified so that it is recorded on the Council Contracts Register [rule:CPR-36], and the register of contracts is published [rule:CPR-08]. [CPR-36, CPR-08, metric:$.tests.off_contract.no_exact_match] Owner: relevant Service Director.

**T-3.2. Test.** For each supplier drawn in T-3.1 obtain the council's contracts register entry. Compare the entry with the award and the published register as [rule:CPR-36] and [rule:CPR-08] require. Pass: the contract is on the register with its value and duration, and appears in the published register. [CPR-36, CPR-08, metric:$.tests.off_contract.no_exact_match]  
**Evidence to inspect:** Council contracts register entry, published register of contracts  
**Sample:** Document test on the register entries of the suppliers already drawn in T-3.1; the register is held outside the public data, so there is no separate transaction sample.

**C-3.3. Expected control.** Where an award relies on an exemption from competition, either because the contract is excluded under the Procurement Legislation [rule:CPR-69] or because it is awarded under a Purchasing Scheme with no further competition [rule:CPR-71], the Monitoring Officer gives prior written approval and, where applicable, the relevant board approves. [CPR-69, CPR-71, metric:$.tests.off_contract.no_exact_match] Owner: Monitoring Officer; relevant board where applicable.

**T-3.3. Test.** For each supplier drawn in T-3.1 whose award relies on an exemption from competition, obtain the exemption record. Compare the approval, its date and any board approval with [rule:CPR-69] or [rule:CPR-71], whichever the exemption claims. Pass: the Monitoring Officer's written approval, and the relevant board's approval where applicable, exist and pre-date the award. [CPR-69, CPR-71, metric:$.tests.off_contract.no_exact_match]  
**Evidence to inspect:** Exemption record, Monitoring Officer's written approval, relevant board minutes  
**Sample:** Document test on the exemption records of the suppliers already drawn in T-3.1; exemptions are not visible in the public data, so there is no separate transaction sample.

**C-3.4. Expected control.** Every contract notice published on the CDP is approved and issued by the Service Lead for Procurement and Commissioning or their delegate [rule:CPR-12]. [CPR-12, metric:$.tests.off_contract.no_exact_match] Owner: Service Lead for Procurement and Commissioning or their delegate.

**T-3.4. Test.** For each supplier drawn in T-3.1 whose award has a published contract notice, obtain the notice and its approval record. Compare who approved and issued the notice with [rule:CPR-12]. Pass: the notice was approved and issued by the Service Lead for Procurement and Commissioning or their delegate before publication. [CPR-12, metric:$.tests.off_contract.no_exact_match]  
**Evidence to inspect:** Published contract notice, notice approval and issue record  
**Sample:** Document test on the contract notices of the suppliers already drawn in T-3.1; the notice approval is held in council records, so there is no separate transaction sample.


## R-4: Spend on contracts past their expiry [9 (High; Medium - High)]

**Audit objective.** Obtain assurance that payments to a supplier after its contract term ended were made under an approved extension or a new compliant award.

**C-4.1. Expected control.** An extension to an existing contract is approved by the S151 Officer [rule:CPR-72] before payments continue past the contract's end date. [CPR-72, metric:$.tests.expired_notice_spend.suppliers] Owner: S151 Officer.

**T-4.1. Test.** For each sampled supplier obtain the contract file and any extension approval for the largest payments drawn. Compare the approval and its date with [rule:CPR-72]. Pass: an extension approved by the S151 Officer, or a new compliant award, exists and pre-dates the payments. [CPR-72, metric:$.tests.expired_notice_spend.suppliers]  
**Evidence to inspect:** Extension approval record, contract file, contract award report  
**Sample:** 8 items from `expired-notice-spend.csv`, largest total_gbp first, 3 payments per supplier, excluding suppliers and rows already drawn in T-5.1, T-3.1, (only 8 available); 13 transactions

| # | Row ID | Date | Supplier | Amount | Service |
|---|---|---|---|---|---|
| 1 | `Over500_2026_P03_-_published.xlsx:704` | 2026-06-16 | Hope & Clay (Construction) Ltd | £91,306.75 | Environment |
| 2 | `Over500_2026_P03_-_published.xlsx:58` | 2026-06-03 | BERKSHIRE MECHANICAL SERVICES | £8,250.00 | Development & Housing |
| 2 | `Over500_2026_P03_-_published.xlsx:42` | 2026-06-03 | BERKSHIRE MECHANICAL SERVICES | £6,250.00 | Development & Housing |
| 2 | `Over500_2026_P03_-_published.xlsx:279` | 2026-06-09 | BERKSHIRE MECHANICAL SERVICES | £5,585.00 | Development & Housing |
| 3 | `Over500_2026_P04_-_published.xlsx:856` | 2026-07-14 | Berkshire Womens Aid | £39,569.75 | Public Health & Wellbeing |
| 3 | `Over500_2026_P04_-_published.xlsx:721` | 2026-07-14 | Berkshire Womens Aid | £13,427.75 | Public Health & Wellbeing |
| 4 | `Over500_2026_P02_-_published.xlsx:467` | 2026-05-08 | G7 BUSINESS SOLUTIONS LIMITED | £5,469.78 | Finance, Property & Procurement |
| 4 | `Over500_2026_P03_-_published.xlsx:531` | 2026-06-10 | G7 BUSINESS SOLUTIONS LIMITED | £5,469.78 | Finance, Property & Procurement |
| 4 | `Over500_2026_P03_-_published.xlsx:721` | 2026-06-10 | G7 BUSINESS SOLUTIONS LIMITED | £1,365.00 | Finance, Property & Procurement |
| 5 | `Over500_2026_P02_-_published.xlsx:459` | 2026-05-15 | CACI Limited | £12,071.67 | Children's Social Care |
| 6 | `Over500_2026_P03_-_published.xlsx:686` | 2026-06-22 | Morton Pattison Ltd | £1,102.00 | Environment |
| 7 | `Over500_2026_P03_-_published.xlsx:821` | 2026-06-03 | Davis and Associates Consultancy Limited | £800.00 | Chief Executive |
| 8 | `Over500_2026_P04_-_published.xlsx:58` | 2026-07-20 | Tactical Facilities Management Ltd | £681.94 | Development & Housing |

**C-4.2. Expected control.** Any extension or new award is notified so that it is recorded on the Council Contracts Register [rule:CPR-36]. [CPR-36, metric:$.tests.expired_notice_spend.suppliers] Owner: relevant Service Director.

**T-4.2. Test.** For each supplier drawn in T-4.1 obtain the council's contracts register entry. Compare the recorded term and any extension with [rule:CPR-36]. Pass: the register shows the extension or new award covering the payment dates. [CPR-36, metric:$.tests.expired_notice_spend.suppliers]  
**Evidence to inspect:** Council contracts register entry  
**Sample:** Document test on the register entries of the suppliers already drawn in T-4.1; the register is held outside the public data, so there is no separate transaction sample.


## R-6: Duplicate payments [9 (High; Medium - High)]

**Audit objective.** Obtain assurance that accounts payable controls ensure each payment is made once, against a distinct valid and undisputed invoice.

**C-6.1. Expected control.** Each payment is made against a distinct valid, undisputed invoice, as the contract payment terms require [rule:CPR-47], and accounts payable duplicate checks stop a second payment of the same invoice. [CPR-47, metric:$.tests.duplicates.same_timestamp.groups, history:AUD-15]

**T-6.1. Test.** For each sampled general procurement group obtain the invoice behind every payment in the group. Compare invoice numbers, dates and goods or services with the payment terms [rule:CPR-47]. Pass: each payment matches a distinct valid invoice, or a second payment was identified and recovered. [CPR-47, metric:$.tests.duplicates.same_timestamp.general_procurement_groups]  
**Evidence to inspect:** Invoices, accounts payable duplicate-check report, credit notes or recovery records  
**Sample:** 10 items from `duplicates-groups.csv`, where tier = same_timestamp, tag = general_procurement, largest amount first, excluding suppliers and rows already drawn in T-2.1, T-2.2; 20 transactions

| # | Row ID | Date | Supplier | Amount | Service |
|---|---|---|---|---|---|
| 1 | `Over500_2026_P03_-_published.xlsx:2134` | 2026-06-18 | SEISMIC SEWAGE SYSTEMS LTD | £5,360.00 | Environment |
| 1 | `Over500_2026_P03_-_published.xlsx:2141` | 2026-06-18 | SEISMIC SEWAGE SYSTEMS LTD | £5,360.00 | Environment |
| 2 | `Over500_2026_P03_-_published.xlsx:165` | 2026-06-30 | DANIEL GRIFFITHS T/A BLUEBIRD PASSENGER SERVICES | £2,050.00 | Education & SEND |
| 2 | `Over500_2026_P03_-_published.xlsx:334` | 2026-06-30 | DANIEL GRIFFITHS T/A BLUEBIRD PASSENGER SERVICES | £2,050.00 | Education & SEND |
| 3 | `Over500_2026_P03_-_published.xlsx:716` | 2026-06-25 | AMR CONSULT LTD | £2,046.67 | Education & SEND |
| 3 | `Over500_2026_P03_-_published.xlsx:2413` | 2026-06-25 | AMR CONSULT LTD | £2,046.67 | Education & SEND |
| 4 | `Over500_2026_P03_-_published.xlsx:324` | 2026-06-02 | DANIEL GRIFFITHS T/A BLUEBIRD PASSENGER SERVICES | £1,500.00 | Education & SEND |
| 4 | `Over500_2026_P03_-_published.xlsx:332` | 2026-06-02 | DANIEL GRIFFITHS T/A BLUEBIRD PASSENGER SERVICES | £1,500.00 | Education & SEND |
| 5 | `Over500_2026_P04_-_published.xlsx:163` | 2026-07-22 | DANIEL GRIFFITHS T/A BLUEBIRD PASSENGER SERVICES | £1,500.00 | Education & SEND |
| 5 | `Over500_2026_P04_-_published.xlsx:240` | 2026-07-22 | DANIEL GRIFFITHS T/A BLUEBIRD PASSENGER SERVICES | £1,500.00 | Education & SEND |
| 6 | `Over500_2026_P03_-_published.xlsx:645` | 2026-06-09 | BPR Ltd trading as We Are Lean and Agile | £1,400.00 | Transformation, Customer & ICT |
| 6 | `Over500_2026_P03_-_published.xlsx:646` | 2026-06-09 | BPR Ltd trading as We Are Lean and Agile | £1,400.00 | Transformation, Customer & ICT |
| 7 | `Over500_2026_P02_-_published.xlsx:237` | 2026-05-08 | DANIEL GRIFFITHS T/A BLUEBIRD PASSENGER SERVICES | £1,400.00 | Education & SEND |
| 7 | `Over500_2026_P02_-_published.xlsx:286` | 2026-05-08 | DANIEL GRIFFITHS T/A BLUEBIRD PASSENGER SERVICES | £1,400.00 | Education & SEND |
| 8 | `Over500_2026_P02_-_published.xlsx:482` | 2026-05-06 | Perceptive On Line Ltd T/A Amatis Networks | £1,236.36 | Transformation, Customer & ICT |
| 8 | `Over500_2026_P02_-_published.xlsx:483` | 2026-05-06 | Perceptive On Line Ltd T/A Amatis Networks | £1,236.36 | Transformation, Customer & ICT |
| 9 | `Over500_2026_P03_-_published.xlsx:378` | 2026-06-30 | Perceptive On Line Ltd T/A Amatis Networks | £1,236.36 | Transformation, Customer & ICT |
| 9 | `Over500_2026_P03_-_published.xlsx:399` | 2026-06-30 | Perceptive On Line Ltd T/A Amatis Networks | £1,236.36 | Transformation, Customer & ICT |
| 10 | `Over500_2026_P03_-_published.xlsx:2127` | 2026-06-16 | Reading Refugee Support Group | £1,198.35 | Development & Housing |
| 10 | `Over500_2026_P03_-_published.xlsx:3077` | 2026-06-16 | Reading Refugee Support Group | £1,198.35 | Development & Housing |

**T-6.2. Test.** For each sampled placement group obtain the invoices and the placement agreement. Compare each payment with the agreed charges and the payment terms [rule:CPR-47]. Pass: each payment is a distinct agreed charge for a distinct period or person, or a second payment was identified and recovered. [CPR-47, metric:$.tests.duplicates.same_timestamp.placement_groups]  
**Evidence to inspect:** Invoices, placement agreements, accounts payable duplicate-check report  
**Sample:** 10 items from `duplicates-groups.csv`, where tier = same_timestamp, tag = care_or_education_placement, largest amount first, one item per supplier_norm; 24 transactions

| # | Row ID | Date | Supplier | Amount | Service |
|---|---|---|---|---|---|
| 1 | `Over500_2026_P02_-_published.xlsx:2246` | 2026-05-19 | Phoenix Child Care Limited -The Grange School | £32,711.33 | Education (DSG Funded) & Other Education Grants |
| 1 | `Over500_2026_P02_-_published.xlsx:2248` | 2026-05-19 | Phoenix Child Care Limited -The Grange School | £32,711.33 | Education (DSG Funded) & Other Education Grants |
| 2 | `Over500_2026_P03_-_published.xlsx:2191` | 2026-06-17 | Oaklands SEN School Berkshire Limited | £20,534.90 | Education (DSG Funded) & Other Education Grants |
| 2 | `Over500_2026_P03_-_published.xlsx:2192` | 2026-06-17 | Oaklands SEN School Berkshire Limited | £20,534.90 | Education (DSG Funded) & Other Education Grants |
| 2 | `Over500_2026_P03_-_published.xlsx:2193` | 2026-06-17 | Oaklands SEN School Berkshire Limited | £20,534.90 | Education (DSG Funded) & Other Education Grants |
| 2 | `Over500_2026_P03_-_published.xlsx:2314` | 2026-06-17 | Oaklands SEN School Berkshire Limited | £20,534.90 | Education (DSG Funded) & Other Education Grants |
| 2 | `Over500_2026_P03_-_published.xlsx:3108` | 2026-06-17 | Oaklands SEN School Berkshire Limited | £20,534.90 | Education (DSG Funded) & Other Education Grants |
| 3 | `Over500_2026_P04_-_published.xlsx:2229` | 2026-07-01 | Brighter Living Care Ltd | £19,317.76 | Adult Social Care |
| 3 | `Over500_2026_P04_-_published.xlsx:2968` | 2026-07-01 | Brighter Living Care Ltd | £19,317.76 | Adult Social Care |
| 4 | `Over500_2026_P03_-_published.xlsx:2157` | 2026-06-03 | Sukhbir Singh and Harvinder Singh T/A Calcot Services for Children (CSFC) | £18,768.75 | Education (DSG Funded) & Other Education Grants |
| 4 | `Over500_2026_P03_-_published.xlsx:2158` | 2026-06-03 | Sukhbir Singh and Harvinder Singh T/A Calcot Services for Children (CSFC) | £18,768.75 | Education (DSG Funded) & Other Education Grants |
| 4 | `Over500_2026_P03_-_published.xlsx:3102` | 2026-06-03 | Sukhbir Singh and Harvinder Singh T/A Calcot Services for Children (CSFC) | £18,768.75 | Education (DSG Funded) & Other Education Grants |
| 5 | `Over500_2026_P04_-_published.xlsx:2483` | 2026-07-29 | Arch Futures | £18,648.00 | Adult Social Care |
| 5 | `Over500_2026_P04_-_published.xlsx:2572` | 2026-07-29 | Arch Futures | £18,648.00 | Adult Social Care |
| 6 | `Over500_2026_P02_-_published.xlsx:2211` | 2026-05-19 | Remedicare Education Services Limited | £18,000.00 | Education (DSG Funded) & Other Education Grants |
| 6 | `Over500_2026_P02_-_published.xlsx:2212` | 2026-05-19 | Remedicare Education Services Limited | £18,000.00 | Education (DSG Funded) & Other Education Grants |
| 7 | `Over500_2026_P03_-_published.xlsx:1440` | 2026-06-24 | LIAISE LODDON LTD | £14,721.68 | Adult Social Care |
| 7 | `Over500_2026_P03_-_published.xlsx:1514` | 2026-06-24 | LIAISE LODDON LTD | £14,721.68 | Adult Social Care |
| 8 | `Over500_2026_P04_-_published.xlsx:1843` | 2026-07-08 | BROADMEAD RESTHOME LTD | £14,058.16 | Adult Social Care |
| 8 | `Over500_2026_P04_-_published.xlsx:1903` | 2026-07-08 | BROADMEAD RESTHOME LTD | £14,058.16 | Adult Social Care |
| 9 | `Over500_2026_P02_-_published.xlsx:2219` | 2026-05-12 | MARY HARE SCHOOL | £13,871.00 | Education (DSG Funded) & Other Education Grants |
| 9 | `Over500_2026_P02_-_published.xlsx:2220` | 2026-05-12 | MARY HARE SCHOOL | £13,871.00 | Education (DSG Funded) & Other Education Grants |
| 10 | `Over500_2026_P02_-_published.xlsx:2234` | 2026-05-11 | The Unicorn School | £13,771.00 | Education (DSG Funded) & Other Education Grants |
| 10 | `Over500_2026_P02_-_published.xlsx:2235` | 2026-05-11 | The Unicorn School | £13,771.00 | Education (DSG Funded) & Other Education Grants |

**T-6.3. Test.** For each sampled general procurement group of same-amount payments made on different dates obtain the invoice behind every payment in the group. Compare invoice numbers, dates, periods and goods or services with the payment terms [rule:CPR-47]. Pass: each payment matches a distinct valid invoice for a distinct supply or period, or a second payment was identified and recovered. Payments drawn in earlier tests that also ask for the invoices are excluded; a supplier also drawn in T-5.1, T-9.1, T-9.3, T-1.2, T-1.3 or T-3.1 is deliberately kept, because those tests ask for a different document (the contract, the award decision record, the purchase order or the quote record). [CPR-47, metric:$.tests.duplicates.different_time.general_procurement_groups]  
**Evidence to inspect:** Invoices, accounts payable duplicate-check report, credit notes or recovery records  
**Sample:** 10 items from `duplicates-groups.csv`, where tier = different_time, tag = general_procurement, largest amount first, one item per supplier_norm, excluding suppliers and rows already drawn in T-2.1, T-2.2, T-1.1, T-4.1, T-6.1; 20 transactions

| # | Row ID | Date | Supplier | Amount | Service |
|---|---|---|---|---|---|
| 1 | `Over500_2026_P02_-_published.xlsx:2160` | 2026-05-12 | TWO SAINTS LTD | £27,147.69 | Development & Housing |
| 1 | `Over500_2026_P02_-_published.xlsx:2161` | 2026-05-13 | TWO SAINTS LTD | £27,147.69 | Development & Housing |
| 2 | `Over500_2026_P02_-_published.xlsx:8` | 2026-05-13 | Pavillion Publishing and Media Ltd | £9,084.60 | Adult Social Care |
| 2 | `Over500_2026_P02_-_published.xlsx:643` | 2026-05-14 | Pavillion Publishing and Media Ltd | £9,084.60 | Executive Director People - Children's Services |
| 3 | `Over500_2026_P03_-_published.xlsx:459` | 2026-06-25 | LOCAL GOVERNMENT PROPERTY CONSULTANTS (LGPC) | £4,925.00 | Finance, Property & Procurement |
| 3 | `Over500_2026_P03_-_published.xlsx:467` | 2026-06-25 | LOCAL GOVERNMENT PROPERTY CONSULTANTS (LGPC) | £4,925.00 | Finance, Property & Procurement |
| 4 | `Over500_2026_P03_-_published.xlsx:427` | 2026-06-17 | BRITISH TELECOM | £4,364.06 | Transformation, Customer & ICT |
| 4 | `Over500_2026_P03_-_published.xlsx:431` | 2026-06-17 | BRITISH TELECOM | £4,364.06 | Transformation, Customer & ICT |
| 5 | `Over500_2026_P02_-_published.xlsx:202` | 2026-05-06 | CRESCENT SIGNS LTD | £2,300.00 | Environment |
| 5 | `Over500_2026_P02_-_published.xlsx:203` | 2026-05-13 | CRESCENT SIGNS LTD | £2,300.00 | Environment |
| 6 | `Over500_2026_P02_-_published.xlsx:233` | 2026-05-05 | Valley Cars | £2,004.00 | Education & SEND |
| 6 | `Over500_2026_P02_-_published.xlsx:234` | 2026-05-06 | Valley Cars | £2,004.00 | Education & SEND |
| 7 | `Over500_2026_P04_-_published.xlsx:128` | 2026-07-28 | Glen Cleaning Company Ltd | £1,533.99 | Children's Social Care |
| 7 | `Over500_2026_P04_-_published.xlsx:129` | 2026-07-28 | Glen Cleaning Company Ltd | £1,533.99 | Children's Social Care |
| 8 | `Over500_2026_P02_-_published.xlsx:754` | 2026-05-13 | AERO PROPERTY CONSULTANTS | £1,280.00 | Education & SEND |
| 8 | `Over500_2026_P02_-_published.xlsx:756` | 2026-05-13 | AERO PROPERTY CONSULTANTS | £1,280.00 | Education & SEND |
| 9 | `Over500_2026_P02_-_published.xlsx:192` | 2026-05-22 | CONNICK TREE CARE | £1,133.00 | Environment |
| 9 | `Over500_2026_P02_-_published.xlsx:196` | 2026-05-28 | CONNICK TREE CARE | £1,133.00 | Environment |
| 10 | `Over500_2026_P04_-_published.xlsx:15` | 2026-07-29 | EDGE TRAINING AND CONSULTANCY LTD | £700.00 | Adult Social Care |
| 10 | `Over500_2026_P04_-_published.xlsx:548` | 2026-07-29 | EDGE TRAINING AND CONSULTANCY LTD | £700.00 | Adult Social Care |


## R-7: Care and education placements and their exemption [9 (High; Medium - High)]

**Audit objective.** Obtain assurance that the placements exemption is applied only on its conditions: the reasons for the choice of provider are recorded, and higher-value arrangements are approved by the relevant board.

**C-7.1. Expected control.** For each individual placement or care package the reasons for the choice of provider are recorded on the individual's case notes [rule:CPR-74]. [CPR-74, metric:$.tests.split_purchases.by_threshold.T25000.placements.windows, history:AUD-18] Owner: Service Directors.

**T-7.1. Test.** For each sampled placement window obtain the case notes for the largest payments drawn. Compare the recorded reasons for the choice of provider with [rule:CPR-74]. Pass: the case notes record the reasons for the choice of provider before the placement started. [CPR-74, metric:$.tests.split_purchases.by_threshold.T25000.placements.windows]  
**Evidence to inspect:** Case notes, placement agreement, provider selection record  
**Sample:** 10 items from `split-purchases-windows.csv`, where dominant_tag = care_or_education_placement, largest window_total first, largest 2 payments per item, one item per supplier_norm, excluding suppliers and rows already drawn in T-6.2; 20 transactions

| # | Row ID | Date | Supplier | Amount | Service |
|---|---|---|---|---|---|
| 1 | `Over500_2026_P04_-_published.xlsx:1850` | 2026-07-08 | BUPA Care Services | £10,400.00 | Adult Social Care |
| 1 | `Over500_2026_P04_-_published.xlsx:1039` | 2026-07-08 | BUPA Care Services | £9,903.62 | Adult Social Care |
| 2 | `Over500_2026_P04_-_published.xlsx:2239` | 2026-07-01 | Affinity Trust Support Ltd | £24,926.00 | Adult Social Care |
| 2 | `Over500_2026_P03_-_published.xlsx:1629` | 2026-06-24 | Affinity Trust Support Ltd | £17,444.96 | Adult Social Care |
| 3 | `Over500_2026_P02_-_published.xlsx:823` | 2026-05-13 | RUSKIN MILL TRUST | £179,236.76 | Adult Social Care |
| 3 | `Over500_2026_P02_-_published.xlsx:1822` | 2026-05-13 | RUSKIN MILL TRUST | £151,859.86 | Adult Social Care |
| 4 | `Over500_2026_P02_-_published.xlsx:1642` | 2026-05-13 | VOYAGE CARE | £14,756.16 | Adult Social Care |
| 4 | `Over500_2026_P03_-_published.xlsx:1465` | 2026-06-10 | VOYAGE CARE | £14,756.16 | Adult Social Care |
| 5 | `Over500_2026_P04_-_published.xlsx:1415` | 2026-07-15 | WEST BERKSHIRE MENCAP | £18,035.64 | Adult Social Care |
| 5 | `Over500_2026_P04_-_published.xlsx:680` | 2026-07-29 | WEST BERKSHIRE MENCAP | £18,035.64 | Adult Social Care |
| 6 | `Over500_2026_P03_-_published.xlsx:1358` | 2026-06-10 | We Are The Care Company Ltd | £7,618.32 | Adult Social Care |
| 6 | `Over500_2026_P03_-_published.xlsx:838` | 2026-06-10 | We Are The Care Company Ltd | £5,175.36 | Adult Social Care |
| 7 | `Over500_2026_P04_-_published.xlsx:649` | 2026-07-08 | PURLEY PARK TRUST LTD | £10,156.00 | Adult Social Care |
| 7 | `Over500_2026_P04_-_published.xlsx:847` | 2026-07-08 | PURLEY PARK TRUST LTD | £9,702.44 | Adult Social Care |
| 8 | `Over500_2026_P02_-_published.xlsx:1454` | 2026-05-01 | GCH (Alder) Ltd t/a Hungerford Care Home | £18,144.00 | Adult Social Care |
| 8 | `Over500_2026_P02_-_published.xlsx:1508` | 2026-05-20 | GCH (Alder) Ltd t/a Hungerford Care Home | £18,144.00 | Adult Social Care |
| 9 | `Over500_2026_P04_-_published.xlsx:2506` | 2026-07-22 | DIMENSIONS (NSO) LTD | £12,436.96 | Adult Social Care |
| 9 | `Over500_2026_P04_-_published.xlsx:3023` | 2026-07-15 | DIMENSIONS (NSO) LTD | £9,452.49 | Adult Social Care |
| 10 | `Over500_2026_P03_-_published.xlsx:2945` | 2026-06-24 | Transparent Care Ltd | £14,388.60 | Adult Social Care |
| 10 | `Over500_2026_P04_-_published.xlsx:2307` | 2026-07-08 | Transparent Care Ltd | £14,388.60 | Adult Social Care |

**C-7.2. Expected control.** Where the exemption is applied to an arrangement above the statutory Threshold, the contract is approved by the relevant board [rule:CPR-75]. [CPR-75, metric:$.tests.high_value_suppliers.by_dominant_tag.care_or_education_placement.suppliers] Owner: relevant board.

**T-7.2. Test.** Obtain the relevant board's approvals of exempted placement arrangements for the period. Compare them with the approval requirement in [rule:CPR-75] for the arrangements drawn in T-7.1. Pass: each arrangement whose value exceeds the Threshold, once the auditor supplies it, has a recorded board approval. [CPR-75, metric:$.tests.high_value_suppliers.by_dominant_tag.care_or_education_placement.suppliers]  
**Evidence to inspect:** Relevant board minutes and decision records  
**Sample:** Document test: the statutory Threshold is null in rules.json, so no value band can be drawn from the data until the auditor supplies it with a source.


## Prepared-by-client (PBC) request list

Derived from the test steps above. Each item names the tests that need it.

| # | Risk | Item requested | For tests |
|---|---|---|---|
| 1 | R-2 | Purchase orders for the sampled payments | T-2.1 |
| 2 | R-2 | Invoices for the sampled payments | T-2.1, T-2.2 |
| 3 | R-2 | Procurement route record for the requirement | T-2.1 |
| 4 | R-2 | Procurement Portal quote records for the sampled payments | T-2.2 |
| 5 | R-2 | Published contract notice | T-2.2 |
| 6 | R-5 | Signed contract and contract award report | T-5.1, T-5.2 |
| 7 | R-5 | Variation and extension approvals | T-5.1, T-5.2 |
| 8 | R-5 | Supplier payment ledger for the contract term | T-5.1 |
| 9 | R-9 | Key Decision and delegated decision records | T-9.1, T-9.3 |
| 10 | R-9 | Written award report and the relevant board's approval | T-9.1 |
| 11 | R-9 | Signed contract and contract award report | T-9.1, T-9.2, T-9.3, T-9.4 |
| 12 | R-9 | Executive decision records and minutes | T-9.2 |
| 13 | R-9 | Purchase orders for the sampled payments | T-9.3 |
| 14 | R-9 | Procurement Portal tender records for the sampled contracts | T-9.4 |
| 15 | R-1 | Purchase orders for the sampled payments | T-1.1, T-1.2, T-1.3 |
| 16 | R-1 | Quote records for the sampled payments | T-1.1, T-1.2 |
| 17 | R-1 | Invoices for the sampled payments | T-1.1 |
| 18 | R-1 | Published invitation to tender | T-1.2 |
| 19 | R-1 | Procurement Portal quote records for the sampled payments | T-1.3 |
| 20 | R-1 | Published contract notice | T-1.3 |
| 21 | R-3 | Signed contract and contract award report | T-3.1 |
| 22 | R-3 | Procurement Portal quote records for the sampled payments | T-3.1 |
| 23 | R-3 | Published contract notice | T-3.1, T-3.4 |
| 24 | R-3 | Council contracts register extract | T-3.2 |
| 25 | R-3 | Monitoring Officer's prior written approval of exemptions | T-3.3 |
| 26 | R-3 | Relevant board minutes and decision records | T-3.3 |
| 27 | R-3 | Contract notice approval records | T-3.4 |
| 28 | R-4 | Variation and extension approvals | T-4.1 |
| 29 | R-4 | Signed contract and contract award report | T-4.1 |
| 30 | R-4 | Invoices for the sampled payments | T-4.1 |
| 31 | R-4 | Council contracts register extract | T-4.2 |
| 32 | R-6 | Invoices for the sampled payments | T-6.1, T-6.2, T-6.3 |
| 33 | R-6 | Accounts payable duplicate-check report | T-6.1, T-6.2, T-6.3 |
| 34 | R-6 | Credit notes or recovery records | T-6.1, T-6.3 |
| 35 | R-6 | Placement agreements for the sampled payments | T-6.2 |
| 36 | R-7 | Case notes recording the choice of provider | T-7.1 |
| 37 | R-7 | Placement agreements for the sampled payments | T-7.1 |
| 38 | R-7 | Relevant board minutes and decision records | T-7.2 |
