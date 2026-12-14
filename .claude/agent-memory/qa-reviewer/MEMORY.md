# qa-reviewer memory

How-to lessons this agent keeps between runs: input quirks, pitfalls and their fixes, method notes the auditor gave.
Never figures, supplier names, findings or ratings (SPEC.md §19). Keep under 150 lines.

- Interpreter on Windows: `.venv/Scripts/python scripts/checks/run_checks.py` from the project root works (cd into the root first; cwd resets).
- SendMessage to "lead" does not resolve when the lead is the main session; send to "main" instead.
- Before CHALLENGER DONE, trace FAILs on a missing challenges.md or open rows are expected; record them in the run history only, route nowhere.
- A subagent may be forced to hand back while waiting; it is resumed by the next teammate message, so state the pending step clearly in each handback.
- An old review.md from an earlier run may hold a partly filled sign-off block. The whole-file rewrite empties it (correct, since a new pack needs a new sign-off), but say so to the lead in the QA DONE message.
