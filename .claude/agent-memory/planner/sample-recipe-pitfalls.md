---
name: sample-recipe-pitfalls
description: build_pack.py sample recipe behaviours that cause empty or thin samples (exclude_drawn_in, memo cites, where on float columns)
metadata:
  type: feedback
---

- `exclude_drawn_in` excludes whole **suppliers** already drawn, not just rows. A supplier-file test in a narrow value band (e.g. Key Decision / Executive bands from `high-value-suppliers.csv`) can yield no transactions once earlier supplier tests are excluded. Fix: drop the exclusion for a test that asks for a *different document* (decision record vs award file) and say so in the step.
  **Why:** builder FAIL "sample recipe yielded no transactions". **How to apply:** before adding exclusions to a later band test, try a scratch build with `build_pack.py <plan> --out-dir <scratch>` to compare variants without touching outputs.
- Exclusions also thin rows samples: threshold-clustering at the three-quote band dropped to a couple of items after excluding the split-window tests. Watch "(only N available)" in audit-program.md.
- `where` equality on a float column (`threshold` = 1000.0) works with a plain integer in the recipe.
- A `[rule:CPR-NN]` in **memo** prose does not count as cited for the `trace:` line; only risks, controls and tests count. Place such a rule in `rules_not_tested` or cite it in a control/test where it is genuinely the criterion.
- Adding every possible exclusion is not always right: the challenger itself asked to reverse one that thinned a band test. Exclude only where the later test asks for the same document; where it asks for a different document, keep the overlap and say so in the step and in the memo's overlap sentence.
- Rules cited only by an out-of-scope rated risk count as cited, so they cannot also go in `rules_not_tested` (skill §5). Disclose that in a memo limitation instead.
- Owner on a control: copy the approver of the rule the control mainly rests on (e.g. the band rule, not the general Key Decision rule); the challenger checks it against that rule.
- Groups recipes accept `distinct_by` (one item per supplier), which stops overlapping windows of one supplier filling the sample.
- Keep `risks[]` in the gate's order (skill §1). The builder does not enforce it, but it decides which tests can be named in `exclude_drawn_in`.
- Excluding every earlier test can push a sample down to one supplier's small items; the challenger raised that against a change made for an earlier challenge. Exclude only the tests that ask for the same document, add `distinct_by`, and check row overlaps between the scratch `samples/*.csv` files (print counts only).
- When a step gains a new rule check, add a matching clause to its Pass, and when a sample falls short of n, add a memo limitation saying why. The challenger raises both as round-two challenges.
- Team addressing: the lead may be listed as `main`, not `lead`; use the name the agent list shows.
- `run_checks.py` trace check fails with "challenges.md missing" until the challenger writes it; that is expected on v1, not a plan fault.
