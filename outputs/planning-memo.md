# Procurement audit: planning memo

*Generated 2026-12-13 by `build_pack.py` from `audit-plan.json`, `risk-register.md` (revision 3), `auditor-comments.md` by Shivani Bhat dated 2026-12-13, `rules.json` and `analytics.json`. Status: DRAFT for challenge, QA review and auditor sign-off.*

**Indicators, not findings.** Every test below checks a control against a pattern in public data. Nothing here asserts wrongdoing by the council, a department, an officer or a supplier.

## Purpose

This memo plans an internal audit of the council's procurement controls. It turns the risks the auditor approved at the register gate into control objectives, tests and transaction samples that can be carried into fieldwork.
Every pattern named here is a risk indicator to investigate and a control to test. Nothing in this pack says that any supplier, officer or service has acted wrongly.

## Background

The council publishes its expenditure over the publication threshold. The audit population is that published data: payments totalling £66,266,097.12 between 2026-05-01 and 2026-07-31, covering 3 months after exclusions.
Analytics run over every payment flagged 321 general procurement windows where payments to one supplier together reach a threshold none reaches alone, 731 payments just below a quote or tender threshold, 8 suppliers whose spend rate runs ahead of the contract's award rate, 626 high-value suppliers with no exactly matching contract notice, 8 suppliers paid after every matched notice had ended and 527 groups of same-amount payments in the same payment run.
Past audits on the related themes (Contract Letting, Accounts Payable and the purchase of residential and nursing care) gave Reasonable Assurance; none was adverse, so no repeat-finding uplift was applied to any rating.

## Scope

The register lists 9 rated risks. The auditor recorded 10 decisions by Shivani Bhat dated 2026-12-13: 8 risks are approved and in scope, and 2 are not.

| ID | Risk | Score | Band | Decision | Auditor comment |
|---|---|---|---|---|---|
| R-2 | Splitting to avoid a threshold | 12 | Medium - High | approve |  |
| R-5 | Spend over the awarded value | 12 | Medium - High | approve |  |
| R-9 | Key Decision and delegated-authority approvals at the higher bands | 12 | Medium - High | amend | likelihood should be 3 as during the team run challenger found out that the split purchase check did find 4 groups of payment to one supplier within 30 days and that would add up to the key decision level (auditor override applied) |
| R-1 | Quotes and tenders at the thresholds | 9 | Medium - High | approve |  |
| R-3 | High-value suppliers without evidence of a compliant award | 9 | Medium - High | approve |  |
| R-4 | Spend on contracts past their expiry | 9 | Medium - High | approve |  |
| R-6 | Duplicate payments | 9 | Medium - High | amend | update the likelihood to 3 and impact score as 3 both they seem to be high as the money is a maximum, not a loss and there could be some payments that could be actually done twice (auditor override applied) |
| R-7 | Care and education placements and their exemption | 9 | Medium - High | approve |  |

**Not in scope**

- R-8: Waivers and exceptions: approve; rated, recommended out of scope; approved as rated
- R-10: Grants: reject; Rejected by the auditor at the gate: "there are no rules for grants"

## Approach

For each approved risk the plan names the controls the Contract Rules require and tests each one on a sample drawn by script from the analytics files. Samples are sized by the approved risk score: ten items for a score of nine or more and five below it.
Samples focus on general procurement; care and education placements are sampled only under the placements risk, because the Rules exempt them from competition on conditions of their own [rule:CPR-74].
Where two tests draw from overlapping files and ask for the same document, the later test excludes the suppliers and payments already drawn, so no document is requested twice for the same payment. The deliberate overlaps are tests that ask for a different document for the same payment: the decision-level tests, which ask for the award decision record; the anti-splitting windows, which ask for the procurement route record; and the three-quote test under the threshold risk, which asks for the quote record rather than the variation approval or the decision record. Each step says so. Where the public data cannot carry the population (a contracts register entry, a board approval, a notice approval, a tender record), the test is a document test on the suppliers already sampled.
Each test follows the same order: obtain the record for the sampled item, compare it with the rule's requirement, and conclude against a stated pass condition. Exceptions are reported as matters for management to explain, not as conclusions on the data alone.

The programme holds 19 expected controls and 22 test steps, with 263 sampled transactions worth £27,415,701.02, each traceable to its row in the council's published workbooks (see `audit-program.md` and `outputs/samples/`).

## Rules coverage

27 of 75 rules in `rules.json` are cited by a risk, a control or a test. The remaining 48 are not tested in this audit, for these reasons:

- Evidence is held in council records outside the public data; not tested in this audit: CPR-03, CPR-09, CPR-10, CPR-15, CPR-16, CPR-17, CPR-18, CPR-19, CPR-20, CPR-30, CPR-32, CPR-33, CPR-35, CPR-37, CPR-38, CPR-39, CPR-40, CPR-41, CPR-42, CPR-43, CPR-44, CPR-45, CPR-46, CPR-48, CPR-49, CPR-50, CPR-51, CPR-52, CPR-53, CPR-54, CPR-55, CPR-56, CPR-57, CPR-59, CPR-70
- Definition or general duty with no testable action: the published payment data this duty produces is the audit population itself: CPR-06
- Relates to a risk the auditor placed out of scope: CPR-23, CPR-24, CPR-25, CPR-27, CPR-29
- Depends on a statutory threshold still null in rules.json; cannot be tested until the auditor supplies it with a source: CPR-01, CPR-11, CPR-14, CPR-31, CPR-58, CPR-60, CPR-61

## Limitations

- The spend data lists published payments over the publication threshold only; lower-value purchases and purchase-card spend are not in the population.
- The contracts data is a Contracts Finder notice export, not the council's contracts register: Contracts Finder carries only awards above its publication threshold; it is a notice export, not a register. A missing notice is a prompt to check the register, never evidence.
- The statutory procurement thresholds are still null in rules.json. Rules that depend on them are listed as not tested, and the placements board-approval test is a document test until the auditor supplies the threshold with a source.
- The spend-versus-award ratio compares an annualised estimate of three months of spend with an average award rate; a variation, extension or uneven profile can explain it.
- Payments to suppliers published as 'Redacted' (2,015 rows) are excluded from every supplier-level test and sample.
- Duplicate-payment groups measure a potential excess, which is an upper bound and not a confirmed loss; many groups are regular placement charges.
- The decision-level samples band suppliers on an annualised estimate of period spend, not on Total Contract Value, which the public data does not carry; the drawn population can understate the Key Decision and Executive bands, and the contract value is confirmed from the award file.
- The waiver and exception rules cited only by the waivers risk, which the auditor placed out of scope, have no control or test in this pack, although the coverage count includes them as cited by a rated risk.
- The three-quote band test under the threshold risk (T-1.3) draws fewer than ten payments: only that many general procurement payments just below the three-quote threshold remain once the payments already drawn in T-2.2, which asks for the same quote record, are excluded. The programme states the number drawn.

## Review and sign-off

The challenger's points and their status are in `challenges.md`; points marked *for the auditor* need a decision at sign-off. The QA reviewer's checks and verdict are in `review.md`, which ends with the sign-off block.
