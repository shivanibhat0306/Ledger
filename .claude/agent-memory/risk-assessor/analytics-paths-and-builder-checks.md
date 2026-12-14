---
name: analytics-paths-and-builder-checks
description: Metric path shapes in analytics.json that resolve, a safe way to list them, and what build_register.py flags as a literal figure
metadata:
  type: reference
---

- Safe inspection: a short `python -c` walker over analytics.json that prints scalar leaves and skips any key starting `top20`. Output is long; filter with grep by test name.
- Path shapes that resolve to scalars: `$.tests.<test>.by_threshold.T<value>.<field>`, `...by_threshold.T<value>.general_procurement.windows`, `...placements.windows`, `...tag_split.care_or_education_placement.rows`, `$.tests.duplicates.same_timestamp.potential_excess_gbp`, `$.tests.high_value_suppliers.by_dominant_tag.<tag>.suppliers`, `$.tests.<test>.caveat` (a string, so it can be cited).
- `duplicates.rule_ids` is empty; cite the Accounts Payable audit instead of inventing a rule.
- Builder literal-figure check (NUM_RE) is `£digit` or any 3+ digit number; it runs on statements, justifications and limitations (and placeholders/citations are stripped first). Never type a figure from the data, in digits or in words: use a {{$.path}} placeholder, or keep statements qualitative. Avoid years and money in prose.
- Re-run: `auditor_override` is a risk-level field (sibling of `recommend_in_scope`), not inside `likelihood`/`impact`. `revision` sits at top level; rejected risks go to `excluded` with `id`. Verify with `build_pack.py --gate` after the build.
- Later re-runs: decisions from earlier revisions stay in auditor-comments.md. A row whose amend was already applied (scores match, comment unchanged) needs no new edit; only new or changed rows are applied, while `revision.changed` keeps the old entries. When an override contradicts a limitations line (for example "rule-only, set at 2"), add a note that the auditor overrode it so the limitation stays true.
- To find what is new since the last revision, compare the comments file's mtime with the register's build time and check the "Scope and general comments" section: the auditor may add a note there after the build. A general comment that only edits `limitations` still raises `revision.number`; `revision.changed` gets no new entry (it only takes amended/rejected), and the builder accepts that.
- history_index keys: audit ids, risk_themes ids (RT-NN), discrepancy ids, gap `item`, and `scoring_method`.
