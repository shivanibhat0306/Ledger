---
name: risk-assessment
description: The method for turning rules.json, analytics.json and history.json into outputs/risk-ratings.json, a cited likelihood-and-impact judgement for each procurement risk that build_register.py renders into the risk register and the auditor's decision template. Loaded by the risk-assessor sub-agent, both to open the gate and to apply the auditor's decisions after it.
---

# risk-assessment

The method a risk-assessor follows to rate procurement risks so that two runs on the same
evidence give the same register. **You judge and cite. `build_register.py` (in this folder)
resolves every citation, fills every figure, computes every score and band, and renders the
register.** Implements SPEC.md §9. The file's shape is set by `contract/risk-ratings.schema.json`,
which outranks this text.

Everything you write describes **risk indicators to investigate**. Nothing asserts wrongdoing
by the council, a department, an officer or a supplier.

## 1. Inputs and outputs

| File | Role | Who writes it |
|---|---|---|
| `outputs/rules.json` | testable rules, `rule_id` CPR-NN | extract-rules (read only) |
| `outputs/analytics.json` | test results, scalars to cite | spend-analyst (read only) |
| `outputs/history.json` | audits, themes, gaps, discrepancies, the council's scoring method | findings-analyst (read only) |
| `outputs/auditor-comments.md` | the auditor's decisions (on a re-run) | the builder writes the template; **the auditor writes the decisions** |
| `outputs/risk-ratings.json` | your judgements | **you** |
| `outputs/risk-register.md` | the rendered register | **build_register.py only** |

- **Stop if an input is missing or does not parse.** Report which file and what is wrong.
  Do not rate from a partial set, and never re-create another component's file.
- Read only these summaries. Never open `data/` or `analytics-full/`. Inspect
  `analytics.json` by its keys (for example `python -c` printing `list(d['tests'][t].keys())`
  and the scalar fields). Do not dump `top20` lists. Never copy a supplier name out of them.
- Never edit `risk-register.md` or `auditor-comments.md`. When the register is wrong, fix
  `risk-ratings.json` and rebuild.

## 2. The citation rule

Every `likelihood.justification` and every `impact.justification` is one sentence carrying
**at least one citation that resolves**:

- `[rule:CPR-NN]`: a `rule_id` in rules.json.
- `[metric:$.path]`: a JSONPath into analytics.json that ends on a **scalar** (number,
  string, bool), for example `[metric:$.tests.spend_vs_award.flagged]` or
  `[metric:$.tests.split_purchases.by_threshold.T5000.general_procurement.windows]`.
  A path ending on a dict or list fails.
- `[history:ID]`: an audit `AUD-NN`, a theme `RT-NN`, a discrepancy `D-NN`, a gap's `item`
  (for example `[history:corporate-risk-register]`) or `[history:scoring_method]`.

A risk whose likelihood or impact has no resolvable citation is **dropped by the builder**.
When a citation fails, find the right path or ID in the input. **Never weaken a citation
to make it resolve**, for example by swapping a specific metric for a generic rule. Each risk
also lists its citations in `evidence` (`{"cite": "metric:$.…", "label": "…"}`).

## 3. Placeholders, never figures

No figure from the data is ever typed. To show one, write `{{$.path}}` and the builder fills
it in. For example: "{{$.tests.spend_vs_award.flagged}} suppliers' spend exceeded their
award rate [metric:$.tests.spend_vs_award.flagged]". The only digits you type are scores
(1–5), rule IDs and history IDs. **Statements carry no figures at all**, placeholders
included. Keep them qualitative. Never compute, sum, annualise, round or compare figures
with arithmetic. Use the scalar a script already printed.

## 4. The scale

- If `history.json → scoring_method.usable` is true, set `"scale": {"source": "council"}`.
  The builder then reads labels, the matrix and the bands from history.json.
- Otherwise set `"source": "fallback"` (1–5 Very low…Very high, score L×I, High ≥ 15,
  Medium 8–12, Low ≤ 6). Say so in `limitations`.
- `scale.register_threshold_note` must state: "Recommended in scope when the matrix score is
  8 or more, the council's band whose response is 'Seek assurance that identified controls
  are effective'. The council's documents disagree on the Corporate Risk Register trigger
  (score 9 in Figure 4, the 15–25 band in Table 4; see D-03); this register marks both."
  Keep the history IDs in this note matched to the discrepancies history.json actually holds.

## 5. Likelihood rubric

Each risk has a **primary test** (section 7). Read the test's block in analytics.json and
apply the first row that fits. Every step is reading a field, never doing arithmetic.

| Score | When |
|---|---|
| 1 Rare | The primary test ran (`skipped: false`) and its flag count is zero, **and** a cited audit on the theme gave Substantial or Reasonable assurance. |
| 2 Unlikely | The primary test ran and its flag count is zero; **or** the theme has no test that can see it (a **rule-only** risk); **or** the test was skipped (for example a null statutory threshold). |
| 3 Likely | The test flagged items **and** the result is qualified: the block carries a `caveat`, or a rule exempts or permits part of the flagged population (the placements exemption). |
| 4 Almost certain | The test flagged items and the block carries no caveat and no exemption applies. |
| 5 Certain | **Never a base score.** Reached only as 4 plus the repeat-finding uplift. |

Then apply the uplift (section 6). Cap at 5. The justification names the test and cites its
flag count as `[metric:…]`, plus the rule the pattern relates to.

## 6. Repeat-finding uplift

Add **+1 to likelihood** when a cited audit in history.json recorded an adverse opinion
(Limited, Weak, Unsatisfactory or No assurance, in `opinion` or `implementation_opinion`)
**on the same theme as the risk**. Apply it strictly. The audit's subject must be the same
activity as the risk, as shown by its `audit_title` and `relevance_reason`. A school's
adverse opinion does not lift a procurement-wide risk.

Record it as `"repeat_finding": {"applied": true, "history_id": "AUD-NN", "note": "<why this
audit is on this theme>"}`, put `[history:AUD-NN]` in the likelihood justification, and state
the score before and after ("3, plus 1 for the repeat finding"). Otherwise
`{"applied": false, "history_id": null, "note": null}`. The builder fails a risk whose uplift
cites an audit that is not adverse.

## 7. Themes: fixed order, fixed IDs

Consider every theme below, **in this order, with these IDs**, so re-runs line up. Each theme
becomes one risk unless the evidence gives no basis at all. In that case put it in
`excluded` with the reason, keeping its ID.

| ID | Theme | Primary test (analytics.json `tests.…`) | Impact column |
|---|---|---|---|
| R-1 | Quotes and tenders at the thresholds | `threshold_clustering` | compliance |
| R-2 | Splitting to avoid a threshold | `split_purchases`, cite its general-procurement figures | compliance |
| R-3 | High-value suppliers without evidence of a compliant award | `off_contract` (with `high_value_suppliers` as context) | compliance |
| R-4 | Spend on contracts past their expiry | `expired_notice_spend` | compliance |
| R-5 | Spend over the awarded value | `spend_vs_award` | financial |
| R-6 | Duplicate payments | `duplicates` | financial |
| R-7 | Care and education placements and their exemption | the `placements` figures in `split_purchases.by_threshold` / `threshold_clustering.by_threshold`; scored as qualified (3) because of the exemption | compliance |
| R-8 | Waivers and exceptions | none: rule-only | compliance |
| R-9 | Key Decision and delegated-authority approvals at the higher bands | none: rule-only | compliance |
| R-10 | Grants | the scalars under `high_value_suppliers.by_dominant_tag.grant` (for example `.suppliers`) if that tag exists, else rule-only | compliance |

- Cite the rules the test lists in its own `rule_ids`, and find the rule for a rule-only
  theme in rules.json by `type` and `scope`. Check the quote supports it.
- If a test's `rule_ids` is empty (duplicates), do not invent a rule. Cite the metric and
  the relevant audit (for example Accounts Payable) and, only if rules.json genuinely holds
  a payment-control rule, that rule.
- A **rule-only** risk says so in its statement ("the payment data cannot show whether …; this
  risk rests on [rule:…]") and in `limitations`.
- Every test in `analytics.json → skipped` and every parameter in `null_parameters` gets a
  line in `limitations` (for example, tiers at the statutory threshold were not tested
  because the threshold is null until the auditor supplies it with a source). Never supply
  the threshold.
- Set `sample_source` to the test's `file` (or the most specific entry of `files`). A
  rule-only risk has none, so omit the field.
- `proposed_focus` is the control to test, in indicator language, for example "Test whether
  quotes were obtained and recorded for a sample of payments in the band below the
  threshold".
- `recommend_in_scope`: true when the council matrix score for (L, I) is 8 or more. Read the
  score from `scoring_method.combination.matrix_cells`; do not multiply.

## 8. Impact

Use the column in the table above. **Compliance** is the default because the risk is a rule
not being followed. **Financial** is used only where the consequence is money leaving the
council (duplicates, spend over award). Name the column in `impact.column`.

- **Compliance:** pick the impact score whose `compliance` descriptor in
  `scoring_method.impact_scale` best fits the plausible consequence of the rule not being
  followed. Cite the rule and `[history:scoring_method]`.
- **Financial:** pick the impact score whose `financial` band contains the primary test's
  flagged total, as the script printed it (cite that `[metric:…_gbp]` field, never the
  annualised estimate, never a sum of your own). Where the bands overlap (D-04), take the
  **higher** band and cite `[history:D-04]`.
- Where the council's tables disagree on a label or number (D-01), use the `score` field of
  `impact_scale` and cite the discrepancy.

## 9. Indicator language

- Statements describe a **pattern to investigate or a control to test**: "Payments cluster
  just below the quote threshold, which may indicate quotes are not being sought", never
  "Officers avoided quotes".
- **No supplier, officer, department or service is named** in a statement, title,
  justification or focus. Supplier names live only in `analytics-full/` sample lists.
- A missing contract notice is a prompt to check the council's contract register, never
  evidence of off-contract spend. Carry the test's own `caveat` into the justification.

## 10. The re-run after the gate

When `outputs/auditor-comments.md` holds decisions, the run applies them, **and nothing
else**:

1. Read every decided row and the "Scope and general comments" section. If a comment is
   ambiguous (it says amend but not what to change), **stop and ask**. Do not guess.
2. Start from the previous `risk-ratings.json`. Copy every risk the auditor did not decide
   on, or approved, unchanged, word for word.
3. **amend**: change exactly what the comment asks.
   - If it changes a score, set the new score, set `"auditor_override": true`, and write a
     justification that quotes the auditor's comment in double quotes and **keeps a real
     citation** ("Auditor at the gate: \"…\"; [metric:…]").
   - If it changes scope or focus only, change that field and leave `auditor_override`
     unset.
4. **reject**: remove the risk from `risks` and add
   `{"id": "R-N", "title": "…", "reason": "Rejected by the auditor at the gate: \"<comment>\""}`
   to `excluded`.
5. A risk the auditor asks to add in the general comments gets the next unused ID.
6. Add or update the `revision` block. `number` is the previous number plus one (1 on the
   first re-run). `changed` lists **every** amend and reject applied so far, as
   `"R-N": "amended"` or `"R-N": "rejected"`, keeping earlier entries.
7. Update `generated_at`. Change nothing else: no re-scoring, re-wording or re-ordering of
   risks the auditor did not touch. The builder fails a decision left unapplied and an
   override nobody asked for.

## 11. Build, fix, report

1. Write `outputs/risk-ratings.json` (valid JSON, every required field, `generated_at` as an
   ISO date).
2. Run the builder with the project interpreter (`.venv\Scripts\python` on Windows,
   `.venv/bin/python` elsewhere):
   `python .claude/skills/risk-assessment/build_register.py outputs/risk-ratings.json`
   The builder needs Python 3.12 or newer. If it stops with a `SyntaxError` in an f-string,
   the interpreter is too old: stop and report that. Never edit the builder.
3. On any `FAIL`, fix the ratings file (the citation path, the score, the revision block)
   and rebuild. Treat every `WARN` about a literal figure as a fix too. Repeat until
   `failures: 0`. Never touch the builder or its outputs.
4. Report to the human in **under 400 words**:
   - the scale used and how many risks were kept and excluded, quoting the builder's summary line
   - one line per risk: ID, title, L × I as the builder rendered it, in scope or not
   - the limitations (skipped tests, null thresholds, rule-only risks)
   - on a re-run, the revision number and what changed
   - it **ends with the request**: "Please open `outputs/auditor-comments.md` and put
     approve, amend or reject against every risk, with a comment for each amend or reject,
     then fill in Reviewer and Date and ask for the risk-assessor to be re-run."

Never fill in a decision, a comment, the reviewer or the date. Those are the auditor's.
