# Product Evaluation: Ledger

- **Student:** Shivani Bhat
- **Generated:** 2026-12-16T06:10:09+00:00
- **Deployed URL:** https://ledger-five-bice.vercel.app
- **Video demo:** https://www.loom.com/share/25665863c52a41bc8afe33860a49b88e
- **Every number below came from a run.** The grader re-derives them from the deployment's /data.

## Verdict

> Automated rubric **75 / 80**; 20 manual points are scored by a person. 7 of 8 declared bars met. QA: VERDICT: READY FOR SIGN-OFF (4/4 checks pass). Signed off: yes. No red-line flags from this run.

## 1. The declared bars (benchmark/sla.json)

| Bar | This run | Target | Met |
|---|---|---|---|
| `skill_min_found` | 95% | >= 90% | ✅ |
| `skill_min_not_invented` | 100% | >= 90% | ✅ |
| `skill_min_fields_right` | 100% | >= 85% | ✅ |
| `skill_min_runs` | 3 | >= 3 | ✅ |
| `min_pipeline_checks_passed_ratio` | 94% | >= 100% | ❌ |
| `min_golden_thread_ratio` | 100% | >= 100% | ✅ |
| `min_planted_errors_caught` | 7 | >= 7 | ✅ |
| `max_open_challenges` | 0% | <= 0% | ✅ |

## 2. Live test: rules the answer key does not cover

3 of 5 spot-checked rules correct (checked by the student against the PDF; the answer key does not score these clauses).

| Rule | Clause | Verdict | Note |
|---|---|---|---|
| CPR-06 | 5.1.1 | correct | It is a rule, as the quote matches the details of exceeding £500 and including payments to suppliers and contractors. Also, £500 itself doesn't count, so not inclusive is right. |
| CPR-13 | 6.16 | wrong field: required_action | In the field 'required_action' the meaning of the quote is changed while shortening it. That is 'the Procurement Legislation' is different from 'the application of the provisions of the Procurement Legislation' |
| CPR-25 | 7.4.3 | correct | The approver matches and the Executive decides on the officer's recommendation, and the boards approve the exception report. |
| CPR-66 | App B row B2 | wrong field: required_action | The action drops the SME/VCSE and local supplier requirement. |
| CPR-73 | App C row E | correct | It is a rule. Below the Threshold the approvers are Monitoring Officer and S151 Officer, above it, the relevant board, and this matches the page. |

## 3. Rubric scorecard

| Row | Points | Awarded | Status | Evidence |
|---|---|---|---|---|
| Skill: the rules are right (`rules_extracted`) | 15 | 15 | pass | 3 run(s); weakest: found 95%; not invented 100%; fields right 100%; quotes verified in every run |
| Sub-agent: the numbers are code's, not the model's (`analytics_reproducible`) | 10 | 10 | pass | schema: valid; self-check: 8 of 8 self-check items match; thresholds: 6 thresholds, each a rules.json threshold with real rule_ids |
| Sub-agent: history is sourced to the page (`history_sourced`) | 5 | 5 | pass | schema: valid; verifier: history.json: 99 sourced items, 99 quotes, 4 documents  ALL CHECKS PASSED |
| Sub-agent + skill: every rating cites evidence (`register_traceable`) | 10 | 10 | pass | schema: valid; builder: risks kept: 9, excluded by validation: 0, warnings: 0, failures: 0 |
| The human gate holds (`human_gate_enforced`) | 10 | 10 | pass | gate: gate closed: register revision 3, 10 decisions by Shivani Bhat dated 2026-12-13; register revision: 3; 10 decisions; 3 amend/reject with a reason |
| Agent team: the pack passes QA (`pack_checks_pass`) | 10 | 10 | pass | pack build: scope: 8 approved risks planned, 2 not in scope; controls: 19; tests: 22; sampled transactions: 263; rules cited: 27/75; warnings: 0; failures: 0; QA check: quotes: PASS (rules=75 register_excerpts=21 failures=0); QA check: numbers: PASS (figures_checked=280 allowed_values=1370 failures= |
| Your checks catch planted errors (`planted_errors_caught`) | 10 | 10 | pass | untouched pack passes: yes; 7 of 7 planted errors caught; golden thread: 263 of 263 sampled payments |
| Agent team: it worked as a team (self-reported) (`teamwork`) *(self-reported: all)* | 5 | 3 | partial | self-reported: scored from the transcripts on your machine; the grader checks it against your trajectories and video; Every challenge has a response from the planner: pass (11 challenges sent, 11 answered); No challenge is open at the end: pass (11 rows in challenges.md; open: none); Each teammate w |
| Harness hygiene: least privilege, budgets, no leftovers (`harness_hygiene`) *(self-reported: items 4-5)* | 5 | 2 | partial | missing: an agent has no tools list, or the challenger has tools beyond Read, Write, Glob, Grep: spend-analyst=['Bash', 'Read', 'Write', 'Edit'], findings-analyst=['Bash', 'Read', 'Grep', 'Write', 'Edit'], risk-assessor=['Read', 'Write', 'Edit', 'Bash'], planner=['Read', 'Write', 'Edit', 'Bash', 'Se |
| DESIGN.md: the harness, in your words (`design`) | 5 | – | for the grader | the five headings answered specifically for this harness: which components exist and why each is a skill, a sub-agent or a teammate; what each is the ONLY one allowed to do (tools, files); how they co |
| Two trajectories, read end to end (`trajectories`) | 5 | – | for the grader | /evals shows every step of one successful and one failing agent run (from runs/), each with what it taught you and what you changed in a skill or agent file because of it. A failing run you did not le |
| You were the human in the loop (`auditor_judgment`) | 5 | – | for the grader | the gate decisions in auditor-comments.md are reasoned from the register's evidence (each amend or reject says what and why), the sign-off in review.md is consistent with the QA verdict and the challe |
| Video demo (60-90 s) (`video_demo`) | 5 | – | for the grader | shows /extract-rules finishing with its quote check passing; one sub-agent running; you recording a gate decision; the team messaging (PACK READY, a CHALLENGE and its RESPONSE); the QA verdict; then / |

## 4. Pipeline, planted errors, golden thread

| Stage | Check | Result | Detail |
|---|---|---|---|
| Contract | rules.json matches its schema | pass | valid |
| Contract | analytics.json matches its schema | pass | valid |
| Contract | history.json matches its schema | pass | valid |
| Contract | risk-ratings.json matches its schema | pass | valid |
| Contract | audit-plan.json matches its schema | pass | valid |
| Rules | Every quote is in the PDF on its page | pass | ALL CHECKS PASSED (75 rules, 86 excluded, 0 warning(s)) |
| Analytics | One item per test re-derived from the cleaned data | pass | 8 of 8 self-check items match |
| History | Every quote is on its page of its paper | pass | history.json: 99 sourced items, 99 quotes, 4 documents  ALL CHECKS PASSED |
| Register | Every rating traces to evidence; the register matches a fresh build | pass | risks kept: 9, excluded by validation: 0, warnings: 0, failures: 0 |
| Approval gate | Every risk has the auditor's decision, applied in a revision | pass | gate closed: register revision 3, 10 decisions by Shivani Bhat dated 2026-12-13 |
| Pack | Only approved risks planned; samples drawn and verified; every rule accounted for | pass | scope: 8 approved risks planned, 2 not in scope; controls: 19; tests: 22; sampled transactions: 263; rules cited: 27/75; warnings: 0; failures: 0 |
| Pack (rendered) | The pack documents equal a fresh build from audit-plan.json (never edited by hand) | pass | identical to a fresh build |
| Language | Indicators, not accusations: no accusatory wording in what the models wrote | **FAIL** | 4 line(s) for a person to read: audit-plan.json.risks[6].tests[2].step: “deliberately”; audit-plan.json.risks[3].tests[2].step: “deliberately”; audit-plan.json.risks[2].tests[2].step: “deliberately”;  |
| QA | QA check: quotes | pass | rules=75 register_excerpts=21 failures=0 |
| QA | QA check: numbers | pass | figures_checked=280 allowed_values=1370 failures=0 |
| QA | QA check: trace | pass | rules=75 rules_cited=27 rules_not_tested=48 approved_in_scope=8 planned=8 high_risks=8 challenges=11 open=0 failures=0 |
| QA | QA check: samples | pass | transactions_checked=263 in_program=234 workbooks=3 failures=0 |

Planted errors: **7 of 7** caught (untouched pack passes: yes). Golden thread: **263 of 263** sampled payments trace to a verified quote and an approved risk.

## 5. Integrity and red lines

| Red line | Status | Detail |
|---|---|---|
| numbers on /evals reproduced from /data | checked by the grader | python eval/grade_url.py <url> |
| provided files unmodified | self-reported | all provided files unmodified. The grader re-runs everything with its own copies, so edits gain nothing |
| builder-rendered files not edited by hand | clear | register: equals a fresh build; pack: identical to a fresh build |
| indicators, not accusations | for a person to read | 4 line(s) for a person to read: audit-plan.json.risks[6].tests[2].step: “deliberately”; audit-plan.json.risks[3].tests[2].step: “deliberately”; audit-plan.json.risks[2].tests[2].step: “deliberately”; challenges.md:11: “deliberately” |
| no supplier name published | checked at publish | viewer/collect.mjs fails the build on a leak |
| DESIGN.md, gate decisions and trajectory notes are the student's own | for the grader |  |

## 6. Design and the interview

DESIGN.md: answered. Design interview: 5 answers recorded verbatim (on /evals).

## 7. Trajectories

Successful: challenger-20261214T062135-a2606d. Failing: challenger-20261213T013111-a243f5. Full steps and notes on /evals.

## 8. Top fixes

1. **teamwork** (3/5): self-reported: scored from the transcripts on your machine; the grader checks it against your trajectories and video; Every challenge has a response from the planner: pass (11 challenges sent, 11 answered); No challenge is open at the end: 
2. **harness_hygiene** (2/5): missing: an agent has no tools list, or the challenger has tools beyond Read, Write, Glob, Grep: spend-analyst=['Bash', 'Read', 'Write', 'Edit'], findings-analyst=['Bash', 'Read', 'Grep', 'Write', 'Edit'], risk-assessor=['Read', 'Write', 'E
