# challenger memory

How-to lessons this agent keeps between runs: input quirks, pitfalls and their fixes, method notes the auditor gave.
Never figures, supplier names, findings or ratings (SPEC.md §19). Keep under 150 lines.

- The lead may not resolve as "lead"; send CHALLENGER DONE to "main" when "lead" is unreachable.
- Check overlap between tests from the rendered sample tables in audit-program.md (same row_id in two tests), not only from the recipes; group recipes on overlapping windows can repeat the same rows inside one test unless distinct_by is set.
- exclude_drawn_in excludes suppliers as well as rows, so an accepted exclusion can thin a small sample; re-check sample counts in the next PACK READY (a valid round-two point).
- When asking to fix a sample overlap, ask to exclude only tests that request the same document and to state the other overlaps in the step; a blanket exclusion list strips the high-value end of the population.
- The audit-program skill counts a rule as cited when an out-of-scope risk's rating cites it, and forbids listing it in rules_not_tested too; ask for a memo limitation instead of a rules_not_tested entry.
- Sample recipes that band on three-month total_gbp against contract-value rules under-reach the band; annualised_estimate is in the supplier files.
- When a rule is added to a test, verify the Pass condition cites it too, not only the step text.
- A "null threshold" reason in rules_not_tested can fail when adjacent rules on both sides of the Threshold require the same action (read the band rules together).
- After sending round-one challenges, tell the planner when round two is complete; it waits for that before PLANNER DONE.
- The harness may demand a handback while waiting for teammate messages; hand back an honest status (what is open, what is next). Later messages resume the run.
