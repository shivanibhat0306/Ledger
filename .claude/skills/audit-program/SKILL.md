---
name: audit-program
description: The method for turning the auditor's approved, in-scope risks into outputs/audit-plan.json (expected controls, test steps, sample recipes, request lists, rule coverage and memo text) that build_pack.py validates, samples and renders into the audit planning pack. Loaded by the planner teammate.
---

# audit-program

The method a planner follows to turn the approved risks into an audit planning pack that an
auditor can carry into fieldwork. **You judge: which control, which test, which sample recipe,
which rules are not tested and why. `build_pack.py` (in this folder) checks the gate and the
scope, resolves every citation and placeholder, draws every sample, verifies every sampled
payment exists, checks every rule is accounted for, and renders the pack.** You never type a
row ID, a supplier name or a figure.

Implements SPEC.md §13. The file's shape is `contract/audit-plan.schema.json`; sample sources
are in `contract/files.md`. Both outrank this text. **Proof:** `build_pack.py` prints
`failures: 0`, and `python scripts/checks/run_checks.py` passes numbers and samples.

Everything you write describes **risk indicators to investigate and controls to test**. No
objective, control, step or memo line says a supplier, officer or service did wrong. A missing
contract notice is a prompt to check the council's register, never evidence.

## 1. Gate first

```
python .claude/skills/audit-program/build_pack.py --gate
```

- **It fails:** plan nothing. Report what it printed (undecided risks, or the register not yet
  a revision) and stop. You never fix the register, the ratings or the decisions.
- **It passes:** it prints `approved, in scope: R-x (score), …`. Plan **exactly** those risks,
  in that order: no more, no fewer. A risk under `not in scope` is never planned, even if you
  disagree; rating and scope are the auditor's, already decided. The builder lists the
  out-of-scope risks in the memo itself.
- Note each risk's **score** from that line: it sets the sample size (§4).

## 2. Inputs: read summaries, never whole datasets

| File | What you take from it | Owner |
|---|---|---|
| `outputs/risk-register.md`, `outputs/auditor-comments.md` | titles, scores, the auditor's comments (an amend may narrow the focus) | builder / auditor (read only) |
| `outputs/risk-ratings.json` | each risk's `statement`, `evidence`, `proposed_focus`, `sample_source`, the rules and metrics it cites | risk-assessor (read only) |
| `outputs/rules.json` | `rule_id`, `clause`, `required_action`, `approver`, `threshold_low` / `threshold_high`, `evidence_source` | extract-rules (read only) |
| `outputs/analytics.json` | scalar paths for `{{$.path}}` placeholders and `metric:` citations | spend-analyst (read only) |
| `outputs/analytics-full/*.csv` | **column names only**: `head -3 <file>` | spend-analyst (read only) |
| `outputs/audit-plan.json` | your judgements | **you** |

- Look at an `analytics-full/` file with `head -3` and nothing else: no `cat`, no full
  `pandas` print, no `wc` over rows to "check" a sample. The builder draws and counts.
- Find a metric path with a small script that prints **paths and keys**, not tables
  (e.g. walk `analytics.json` and print `$.tests.<name>` keys). Only a **scalar** can be cited or
  placed; a dict or list fails.
- **An input is missing or does not parse:** stop, send `PLANNER BLOCKED` naming the file and
  the problem. Never re-create or patch another component's file.

## 3. Per risk: objective, controls, tests

For every approved risk write one entry in `risks[]`:

**`objective`**: one sentence: what the audit will conclude on, phrased as assurance over a
control ("Obtain assurance that purchases near a quotation threshold were quoted as the Rules
require"), not as a suspicion.

**`controls[]`**, ids `C-<risk number>.<n>` (R-5 → `C-5.1`, `C-5.2`):
- `control`: the control the Rules require, in plain words, with the rule cited inline as
  `[rule:CPR-NN]` where it helps the reader.
- `cites`: at least one `rule:CPR-NN` (required by the schema). Add `metric:$.path` or
  `history:<id>` where the control rests on them.
- `owner`: **only where the cited rule's `approver` names one**; copy that role, never a person.
  No approver in the rule, no `owner` field. Do not infer one.
- One control per distinct requirement. Do not pad: two or three controls per risk is typical.

**`tests[]`**, ids `T-<risk number>.<n>`, each tied to one of this risk's controls:
- `control`: the `C-` id it tests. Every control needs at least one test.
- `step`: three parts in this order: **obtain** (what record, for which sampled item),
  **compare** (against which rule requirement), **pass** (what a pass looks like). Example:
  "For each sampled payment obtain the quote record. Compare the number of quotes and the
  approver with [rule:CPR-64]. Pass: the required quotes exist and pre-date the order."
- `evidence`: the documents the auditor inspects (quote file, award report, signed contract,
  waiver form, decision record, contracts register entry).
- `cites`: at least one `rule:` **plus the metric the risk rests on** (the `metric:` path the
  rating cited, e.g. `metric:$.tests.spend_vs_award.flagged`).
- `sample`: a recipe (§4).
- `pbc`: the prepared-by-client requests this test needs, one short noun phrase each
  ("Quote records for the sampled payments", "Contract award report"). Reuse the same wording
  across tests for the same document: the builder merges identical items.

Order tests so that any test named in another's `exclude_drawn_in` comes **earlier in the
file** (§4).

## 4. Samples are recipes, never lists

The builder applies the recipe to a file in `outputs/analytics-full/` and draws the payments
itself. You choose the file, the filters, the order and the size.

**Size by score** (from the gate line): `n: 10` for a score of 9 and above; `n: 5` below 9.
If fewer exist the builder takes all and says so; never lower `n` to dodge that.

**General procurement unless the risk is about placements.** Filter on the file's tag column:
`tag` in row files, `dominant_tag` in group and supplier files:
`"where": {"dominant_tag": "general_procurement"}`. A placements risk filters on
`care_or_education_placement` instead.

**Recipes by source file** (check the columns with `head -3` first; a file the spend-analyst
named differently is fine if the columns are there):

| Source | `kind` | Typical recipe |
|---|---|---|
| `threshold-clustering.csv` | `rows` | `where: {tag: …}`, `order_by: "Net amount"`, `distinct_by: "supplier_norm"` (one payment per supplier) |
| `split-purchases-windows.csv` | `groups` | `where: {dominant_tag: …}`, `order_by: "window_total"`, `ids_column: "row_ids"`, `key: "window_id"`, `per_group_n` (largest payments per window) |
| `duplicates-groups.csv` | `groups` | `where: {tier: "same_timestamp"}` first (the stronger tier), `order_by: "amount"`, `key: "group_id"` |
| `off-contract.csv`, `high-value-suppliers.csv` | `suppliers` | `where: {dominant_tag: …}`, `order_by: "total_gbp"`, `per_group_n` |
| `expired-notice-spend.csv` | `suppliers` | `order_by: "total_gbp"`, `per_group_n` |
| `spend-vs-award.csv` | `suppliers` | `where: {flagged: "True"}`, `order_by: "ratio"`, `per_group_n` |
| `spend-clean.csv` | `rows` | payments in a value band (`where_min` / `where_max` on `"Net amount"`, values from `rules.json`, below) |

- **Always set `per_group_n` for `suppliers`** (and usually for `groups`). Without it the
  builder pulls every payment of the supplier, which can be over a hundred. Two or three of the
  largest per item is enough to test the control; say so in the step.
- `descending` defaults to true (largest first). Set `"descending": false` only on purpose.
- **Values in `where_min` / `where_max`** must be copied from a `threshold_low` or
  `threshold_high` field of the cited rule in `rules.json`. Never type a threshold from memory or
  the web. If the rule's threshold is null, the test is a document test (`kind: none`).
- **`exclude_drawn_in`**: when two tests draw from overlapping sources (supplier files overlap
  each other; threshold clustering overlaps split windows), the later test lists the earlier
  test ids so the auditor does not pull the same payments twice. The named test must already
  have been sampled, i.e. appear earlier in the plan.
- **`kind: none` with a `note`** for document or enquiry tests (a waiver register, a decision
  record, a policy walk-through), and when no file carries the population. The note says why
  there is no transaction sample.
- A recipe that yields no transactions is a failure: widen the filter for a reason you can
  state (e.g. drop `distinct_by`), never by switching to an unrelated file.

## 5. Every rule accounted for

Every `rule_id` in `rules.json` must be **cited** (by a rated risk in `risk-ratings.json`, a
control or a test; written as `[rule:CPR-NN]` in prose or `rule:CPR-NN` in `cites`) **or**
listed in `rules_not_tested` under a reason.

- Cite a rule only where it is genuinely the control or the test criterion. **Never cite a rule
  just to raise the coverage count**; the challenger raises coverage challenges, and an honest
  "not tested" is a valid answer.
- Group the rest under these reasons (use the wording; add a clause only if it is true):
  - "Evidence is held in council records outside the public data; not tested in this audit"
  - "Definition or general duty with no testable action"
  - "Relates to a risk the auditor placed out of scope"
  - "Depends on a statutory threshold still null in rules.json; cannot be tested until the auditor supplies it with a source"
- A rule never appears both cited and not tested (the builder warns).
- **The builder's `trace:` line is the count.** A rating counts as citing a rule only where it
  writes `[rule:CPR-NN]` in brackets; do not work out coverage with your own script. Build, read
  the rule ids the `trace:` FAIL lists, and place each one.

## 6. Memo text: placeholders, never figures

`memo` has `purpose`, `background`, `approach`, `limitations`, each a list of short paragraphs
(limitations render as bullets). Under 900 words of your own text in total. The builder writes
Scope, Rules coverage and the counts itself; do not repeat them.

- Every figure is a `{{$.path}}` placeholder resolving to a scalar in `analytics.json`, e.g.
  "payments totalling £{{$.population.total_gbp}} between {{$.population.date_min}} and
  {{$.population.date_max}}". The builder fills and formats it.
- **The builder fails any literal number of three or more digits, or any £ followed by a digit,
  in prose (objectives, controls, steps, evidence, memo).** This includes years ("2026"),
  thresholds ("£25,000") and clause numbers like "S.151". Write "the S151 Officer", "the current
  financial year", "the quotation threshold [rule:CPR-64]".
- Limitations name the data's limits honestly (published payments over a threshold only, a
  notice export not a contracts register, statutory thresholds still null), with placeholders
  for any figure.

## 7. Build, read, fix

```
python .claude/skills/audit-program/build_pack.py
```

Read the last line (`scope: … controls: …; tests: …; sampled transactions: …; rules cited:
a/b; warnings: …; failures: N`) and every `FAIL` above it. Fix **`audit-plan.json` only** and
rebuild until `failures: 0`.

| FAIL says | Fix in the plan |
|---|---|
| `scope: R-x is planned but …` / `… has no plan entry` | plan exactly the gate's list |
| `literal figure typed in prose` | replace with a `{{$.path}}`, a `[rule:…]`, or words |
| `placeholder not resolvable` / `metric path not found` / `not a scalar` | find the real scalar path in `analytics.json` |
| `unknown rule` | a typo in a rule id; check `rules.json` |
| `sample where-column … not in` / `order_by column … not in` | `head -3` the source and use its real column name |
| `exclude_drawn_in names T-x, which has not been sampled before` | move T-x earlier, or remove it from the list |
| `sample recipe yielded no transactions` | loosen the filter for a stated reason (§4) |
| `control has no test` / `test refers to control …` | tie every test to a control of the same risk |
| `trace: N rules neither cited … nor listed` | cite them honestly or add them to `rules_not_tested` (§5) |

**Never edit a rendered file** (`planning-memo.md`, `risk-control-matrix.md`,
`audit-program.md`, `samples/`, `pack-figures.json`). The builder overwrites them; a hand edit
is a fabricated output. Then run `python scripts/checks/run_checks.py` and read its result.

When a challenge or a QA failure asks for a change, the change goes into `audit-plan.json`,
followed by a rebuild. Never into the pack.

## 8. Not this skill's job

- **Rating and scope**: decided by the auditor at the gate. A challenge to either is "for the
  auditor", not a plan change.
- **Challenging the plan**: the challenger's.
- **QA verdicts**: the qa-reviewer runs the checks and writes `review.md`.
- **Sign-off**: the auditor's, at the end of `review.md`.
- **Messages and their prefixes** (`PACK READY vN`, `RESPONSE #n`, `PLANNER DONE vN`):
  the planner's agent definition and `contract/team-protocol.md`.
