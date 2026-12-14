# QA review of the audit planning pack

Pack version checked: v3
Date checked: 2026-12-13
Command: .venv/Scripts/python scripts/checks/run_checks.py

## Results

| Check | Result | Summary |
|---|---|---|
| quotes | PASS | quotes: rules=75 register_excerpts=21 failures=0 |
| numbers | PASS | numbers: figures_checked=280 allowed_values=1370 failures=0 |
| trace | PASS | trace: rules=75 rules_cited=27 rules_not_tested=48 approved_in_scope=8 planned=8 high_risks=8 challenges=11 open=0 failures=0 |
| samples | PASS | samples: transactions_checked=263 in_program=234 workbooks=3 failures=0 |

## Failures

None.

## Run history

- v1: quotes PASS, numbers PASS, trace PASS, samples PASS
- v2: quotes PASS, numbers PASS, trace FAIL (challenges still open), samples PASS
- v3: quotes PASS, numbers PASS, trace FAIL (challenges still open), samples PASS
- v3 (final): quotes PASS, numbers PASS, trace PASS, samples PASS

## Verdict

VERDICT: READY FOR SIGN-OFF (4/4 checks pass)

## Auditor sign-off

Signed off by: Shivani Bhat
Date: 2026-12-13
Decision (sign off / return to the team): sign off
Comment: I am keeping the R-6's impact score as 3. The reason is th £3.7m is the maximum that could haveeb overpaid and it is no a confirmed lodd. also, many matches are regular placement payments. I did raise the likelihood for R-9 as the challenger found a split purchase that was paid in 4 groups of payment to one supplier withing 30 days that add up to the key decision level. Also, there is no rule in the rulebook that covers the duplicate payments and so R-6 controls cite a loosely realted rule.
