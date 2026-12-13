# CLAUDE.md: Assignment 2A, a procurement audit planning system

@AGENTS.md

An agent system that plans an internal audit of a council's procurement from its public
data. It turns the purchasing rulebook into testable rules, analyses every payment against
them, folds in past audit history, rates the risks for a human auditor to approve, and
turns the approved risks into a cross-checked audit planning pack.

**Everything here describes risk indicators to investigate. Nothing asserts wrongdoing by
the council, a department, an officer or a supplier.**

This file is the brief for the running system. `SPEC.md` holds every requirement in full,
one section per component. `contract/` fixes the shape of every file the components hand
each other. Where this file and `SPEC.md` are silent, ask; do not invent.

## How the system works

```
 data/contract-rules.pdf ──(1) /extract-rules  SKILL, run by the human ─────────► outputs/rules.json
                                     │
        ┌────────────────────────────┴──────────────────────────────┐
 (2) spend-analyst  SUB-AGENT                              findings-analyst  SUB-AGENT
     data/spend/*.xlsx + data/contracts.csv                data/committee/*.pdf
     writes and runs Python in scripts/                    reads, sources every item to a page
        │ outputs/analytics.json + analytics-full/                │ outputs/history.json
        └────────────────────────────┬──────────────────────────────┘
 (3) risk-assessor  SUB-AGENT, follows the risk-assessment SKILL
     → outputs/risk-ratings.json → build_register.py → risk-register.md + auditor-comments.md
                                     │
 (4) HUMAN GATE: the auditor approves, amends or rejects every risk in auditor-comments.md;
     the risk-assessor re-runs and the register becomes a revision
                                     │
 (5) AGENT TEAM, led by this session:
       planner      follows the audit-program SKILL → audit-plan.json → build_pack.py →
                    planning-memo.md, risk-control-matrix.md, audit-program.md, samples/
       challenger   → challenges.md; argues with the planner until every point is closed
       qa-reviewer  → runs scripts/checks/, writes review.md; blocks sign-off until all pass
                                     │
 (6) HUMAN GATE: the auditor signs off at the end of outputs/review.md
```

## Design principles: non-negotiable at every step

- **The model reads and judges; Python computes every number.** No agent does arithmetic
  over the data. Figures in prose are `{{$.path}}` placeholders the builders fill.
- **Everything traceable.** Every quote verified word for word against its page; every
  figure from a named script that can be rerun; every rating cites a rule, a metric or a
  past finding; every sampled payment traces to a rule and an approved risk.
- **Indicators, not accusations.** Patterns to investigate and controls to test.
- **Missing or malformed input stops the run.** Nothing is guessed. Figures the documents
  only name (the statutory thresholds) stay null until the auditor supplies them, with a source.
- **Context discipline.** Agents inspect data through `.head()`, `.info()` and aggregates.
  Whole datasets never enter a context window; full lists go to files.
- **Each component owns its files.** Nobody edits a file another component owns, and nobody
  hand-edits a file a builder renders.

## Running it

Python: run the project's scripts with the virtual environment's interpreter
(`.venv/bin/python` on macOS/Linux, `.venv\Scripts\python` on Windows, or `python` with the
venv activated). PDF text: always `python scripts/pdftext.py`, the same poppler engine the
verifiers use.

| Step | Ask Claude Code | Proof it worked |
|---|---|---|
| 1 | `/extract-rules` | `verify_quotes.py` prints ALL CHECKS PASSED |
| 2 | "run the spend-analyst", then "run the findings-analyst" | `python scripts/status.py` |
| 3 | "run the risk-assessor" | `build_register.py` reports no failures |
| 4 | *(you)* decide every risk in `outputs/auditor-comments.md`; then "run the risk-assessor again" | `build_pack.py --gate` passes |
| 5 | "run the agent team for the audit planning pack" | `scripts/checks/run_checks.py`: 4/4 |
| 6 | *(you)* complete the sign-off block at the end of `outputs/review.md` | |

## How the lead runs the team

When the human asks to "run the agent team for the audit planning pack", this session is the
**lead**. The lead starts the team, answers questions, watches for the end and reports. It
never plans, challenges or reviews, and it never writes or patches a file in `outputs/`.
Requirements: SPEC.md §12. Messages and ordering: `contract/team-protocol.md`, which outranks
this text.

**1. Gate first, before anyone is spawned.** Run
`python .claude/skills/audit-program/build_pack.py --gate`.
- It fails: spawn no one. Report to the human what it printed (the undecided risks, or the
  register not yet a revision) and stop. Nothing is planned on an open gate.
- It passes: note the approved, in-scope risk IDs it printed. They go in the report.

**2. Spawn three teammates, by name, from `.claude/agents/`:** `planner`, `challenger`,
`qa-reviewer`. Tell each, in its spawn prompt:
- the gate is closed (quote the line `--gate` printed);
- the other two teammates' names, and that the lead is `lead`;
- to follow its own definition and `contract/team-protocol.md`, using the message prefixes
  exactly, because the grader reads them from the transcripts;
- to write only its own file.

The **planner starts at once**. The **challenger and the qa-reviewer wait for `PACK READY v1`**
from the planner and do nothing before it.

**3. While the team runs, the team runs itself.** Teammates message each other directly.
- Answer a question a teammate sends the lead, briefly, from `CLAUDE.md`, `SPEC.md` or the
  contract. Rating and scope questions are the auditor's, already decided at the gate: say so.
- Relay nothing you were not asked to relay. Do not forward messages, decide challenges, fix
  QA failures or suggest wording.
- A teammate silent with no `DONE` while the others wait on it: send it **one** reminder
  naming the message expected from it (for example "waiting for your `PACK READY v2`"). If
  it still does not answer, treat it as stuck (step 4).

**4. How the run ends.**
- **All three DONE** (`PLANNER DONE vN`, `CHALLENGER DONE`, `QA DONE: …`): shut the three
  teammates down, then go to step 5.
- **`QA DONE: BLOCKED`:** the pack goes **back to the team, never to the auditor**. Send the
  planner the failing checks exactly as QA listed them and ask for a fixed pack. The usual
  protocol follows: `PACK READY`, QA re-runs, a new `QA DONE`. Allow **at most two** such
  returns. If the pack is still BLOCKED after the second, shut the team down and report it as
  **not ready**, with the failing checks. Do not ask the human to sign off.
- **`QA BLOCKED ON INPUT` or `<NAME> BLOCKED`:** the problem is in a file no teammate owns
  (for example `risk-ratings.json`, `analytics.json`, `rules.json`) or the gate. Shut the team
  down and tell the human which file is at fault, what is wrong with it, and which earlier step
  to re-run (the risk-assessor, the spend-analyst, `/extract-rules`). **Never patch the input
  yourself.**
- **A teammate stuck after one reminder:** shut the team down and report who stalled and the
  last message each teammate sent.

**5. Check, then report.** Before reporting, run `python scripts/checks/run_checks.py` yourself
and read its result. The report quotes what the scripts printed, not what the teammates said.
The report to the human is **under 300 words**:
- the approved risks in scope (IDs, from the gate);
- the three documents (`planning-memo.md`, `risk-control-matrix.md`, `audit-program.md`) and
  the sampled-transaction count, as the builder's summary line printed it;
- every challenge marked *for the auditor* in `outputs/challenges.md`, one line each;
- the QA verdict from `outputs/review.md` and the `run_checks.py` result (for example 4/4);
- if READY: the request to complete the sign-off block at the end of `outputs/review.md`. The
  lead never fills it in. If not ready: why, and what happens next, with no sign-off request.

No figure in the report is one the lead worked out. Counts are quoted from the builder and the
checks.
