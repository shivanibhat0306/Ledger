#!/usr/bin/env python3
"""QA check: traceability of the pack.            TODO (YOU) #12

The other three QA checks are provided. This one is yours, because it is the
check that holds the whole harness together: it proves that nothing in the
pack floats free of a rule, an approved risk, or a closed challenge.

It must fail (exit 1, one `FAIL <reason>` line per problem) when ANY of these
is untrue, and pass (exit 0) only when all four hold:

1. Every rule in outputs/rules.json is cited by a rated risk (risk-ratings.json),
   a control or a test (audit-plan.json), or listed in `rules_not_tested` with a
   non-empty reason.
2. Every approved, in-scope risk (auditor-comments.md + risk-register.md) is
   planned with at least one control, every control has at least one test, and
   the risk appears in risk-control-matrix.md and audit-program.md. Nothing that
   is not approved and in scope is planned. No risk in the register is undecided.
3. Every risk whose matrix label is High, Extreme or Very high is in scope, or was
   rejected with a comment, or is listed under "**Not in scope**" in the memo as
   `- R-xx: <title>: <reason>`.
4. outputs/challenges.md exists, has at least one challenge row, every row's
   Evidence cell cites something (a rule, a metric path, an audit/history or
   test/control ID), and no row's Status is `open` or blank.

The contract (do not change it; eval/planted/ and run_checks.py rely on it):
- `python scripts/checks/check_trace.py [OUTPUTS_DIR]`. OUTPUTS_DIR, when given,
  is a folder holding a COPY of the pack (audit-plan.json, the three .md files,
  challenges.md). The register, the decisions, the ratings and rules.json ALWAYS
  come from the project's own outputs/ (IN below). The planted-error evaluation
  copies the pack, plants a mistake in the copy and expects this script to fail.
- Print every failure as a line starting `FAIL `, then exactly one line starting
  `SUMMARY trace:` (format in main()). Exit 1 on any failure, 0 otherwise.
- Read the files; never write any.

Where the formats are defined: contract/files.md (the Markdown tables) and
contract/audit-plan.schema.json. The rendered files are written by the provided
builders, so open a real one to see a row before you parse it.

Done when: `python scripts/checks/run_checks.py` shows trace PASS on your pack AND
`python eval/planted/plant_errors.py` reports 7 of 7 planted errors caught.
"""
import os as _os, subprocess as _sp, sys as _sys
if __name__ == "__main__" and _os.name == "nt" and not _sys.flags.utf8_mode:  # Windows: rerun in UTF-8 mode
    _sys.exit(_sp.call([_sys.executable, "-X", "utf8", *_sys.argv]))  # (£, →, curly quotes in the data)
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
IN = ROOT / "outputs"                                                   # register, decisions, ratings, rules
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "outputs"     # the pack being checked

# Provided helpers -------------------------------------------------------------
CITE = re.compile(r"\[(rule|metric|history):((?:[^\[\]]|\[\d+\])+)\]")   # [rule:CPR-13] [metric:$.a.b[0]] [history:AUD-05]
HIGH = {"high", "extreme", "very high"}                                  # matrix labels that must be in scope or explained
EVIDENCE = re.compile(r"CPR-\d+|\$\.[\w.\[\]]+|\b(?:AUD|RT|D|T|C)-\d+|scoring_method")  # what counts as a citation in challenges.md


def read(path):
    return path.read_text(encoding="utf-8") if path.exists() else ""


def table_rows(text, first_col=r"R-\d+"):
    """Cells of every Markdown table row whose first cell matches first_col, e.g.
    table_rows(register) -> [["R-02", "Requirements split ...", "3", "4", "12", "High", ...], ...]"""
    rows = []
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if cells and re.fullmatch(first_col, cells[0]):
            rows.append(cells)
    return rows


def load():
    """Everything the four checks need, loaded once. Missing files load as empty."""
    return {
        "rules": [r["rule_id"] for r in json.loads(read(IN / "rules.json") or '{"rules": []}')["rules"]],
        "ratings": json.loads(read(IN / "risk-ratings.json") or "{}"),
        "register": read(IN / "risk-register.md"),        # its "## Summary" table: ID | Risk | L | I | Score | Matrix label | Band | CRR rule | Recommend in scope
        "comments": read(IN / "auditor-comments.md"),     # its "## Decisions" table: ID | Risk | Now | Scope now | Decision | Comment
        "plan": json.loads(read(OUT / "audit-plan.json") or "{}"),
        "memo": read(OUT / "planning-memo.md"),
        "matrix": read(OUT / "risk-control-matrix.md"),   # rows start "| R-xx: <title> |"
        "program": read(OUT / "audit-program.md"),        # sections start "## R-xx: <title>"
        "challenges_path": OUT / "challenges.md",         # table: # | Type | Risk | Challenge | Evidence | Ask | Response | Status
    }


# The four checks ---------------------------------------------------------------
# Each function appends one plain-English string per problem to `fails` and
# returns the counts main() prints.

DECISIONS = {"approve", "amend", "reject"}                      # as build_pack.py --gate accepts them
CLOSED = {"resolved", "declined", "for the auditor"}            # contract/files.md: the only closed statuses


def section(text, heading):
    """The lines under `## <heading>` up to the next `## ` heading (tables elsewhere also start with R-xx)."""
    out, inside = [], False
    for line in text.splitlines():
        if line.startswith("## "):
            inside = line[3:].strip() == heading
            continue
        if inside:
            out.append(line)
    return "\n".join(out)


def plan_rule_cites(plan):
    """Rule IDs the plan cites: `rule:CPR-NN` in a cites list, or `[rule:CPR-NN]` in its text."""
    found = set()
    for r in plan.get("risks") or []:
        for kind, ref in CITE.findall(json.dumps(r, ensure_ascii=False)):
            if kind == "rule":
                found.add(ref.strip())
        for item in (r.get("controls") or []) + (r.get("tests") or []):
            for c in item.get("cites") or []:
                if isinstance(c, str) and c.startswith("rule:"):
                    found.add(c.split(":", 1)[1].strip())
    return found


def check_rules_accounted(d, fails):
    """Check 1. Return (cited_rule_ids: set, not_tested: dict rule_id -> reason)."""
    rules = d["rules"]
    if not rules:
        fails.append("rules.json missing or holds no rules: rule coverage cannot be checked")
    cited = set()
    for r in d["ratings"].get("risks") or []:                   # a rating cites a rule only in brackets
        for kind, ref in CITE.findall(json.dumps(r, ensure_ascii=False)):
            if kind == "rule":
                cited.add(ref.strip())
    cited |= plan_rule_cites(d["plan"])
    not_tested = {}
    for i, grp in enumerate(d["plan"].get("rules_not_tested") or [], 1):
        reason = str(grp.get("reason") or "").strip()
        ids = grp.get("rule_ids") or []
        if not reason:
            fails.append(f"rules_not_tested group {i} ({', '.join(ids) or 'no rules'}) has no reason")
        for x in ids:
            if reason or x not in not_tested:
                not_tested[x] = reason
    missing = [x for x in rules if x not in cited and not not_tested.get(x)]
    if missing:
        fails.append(f"{len(missing)} rule(s) neither cited by a rated risk, a control or a test nor listed "
                     f"in rules_not_tested with a reason: {', '.join(missing)}")
    return cited, not_tested


def check_scope(d, fails):
    """Check 2. Return (summary: dict risk_id -> {"label", "band", "scope"},
    decisions: dict risk_id -> {"decision", "comment"}, approved: list, planned: dict)."""
    summary = {}
    for c in table_rows(section(d["register"], "Summary")):
        if len(c) >= 9:
            summary[c[0]] = {"label": c[5], "band": c[6], "scope": c[8]}
    if not summary:
        fails.append("risk-register.md missing or has no Summary table")
    decisions = {}
    for c in table_rows(section(d["comments"], "Decisions")):
        if len(c) >= 6:
            decisions[c[0]] = {"decision": c[4].strip().lower(), "comment": "|".join(c[5:]).strip()}
    if not decisions:
        fails.append("auditor-comments.md missing or has no Decisions table")

    for rid in summary:
        dec = decisions.get(rid, {}).get("decision", "")
        if dec not in DECISIONS:
            fails.append(f"{rid} is undecided: Decision is {dec or 'blank'!r}, not approve, amend or reject")

    in_scope = {r.get("id"): r.get("recommend_in_scope", True) is not False
                for r in d["ratings"].get("risks") or []}
    approved = []
    for rid, v in decisions.items():
        if v["decision"] in ("approve", "amend"):
            if rid not in summary:
                fails.append(f"{rid} is {v['decision']}d but is not in the register's Summary table")
            elif in_scope.get(rid, True):
                approved.append(rid)

    planned = {r.get("id"): r for r in d["plan"].get("risks") or []}
    for rid in planned:
        if rid not in approved:
            fails.append(f"{rid} is planned but is not an approved, in-scope risk")
    for rid in approved:
        r = planned.get(rid)
        if r is None:
            fails.append(f"{rid} is approved and in scope but is not planned")
            continue
        controls, tests = r.get("controls") or [], r.get("tests") or []
        if not controls:
            fails.append(f"{rid} has no control")
        if not tests:
            fails.append(f"{rid} has no test")
        tested = {t.get("control") for t in tests}
        for c in controls:
            if c.get("id") not in tested:
                fails.append(f"{rid}: control {c.get('id')} has no test")
        if not re.search(rf"^\|\s*{re.escape(rid)}:", d["matrix"], re.M):
            fails.append(f"{rid} is not in risk-control-matrix.md")
        if not re.search(rf"^##\s*{re.escape(rid)}:", d["program"], re.M):
            fails.append(f"{rid} is not in audit-program.md")
    return summary, decisions, approved, planned


def check_high_risks(d, summary, decisions, approved, fails):
    """Check 3. Returns nothing."""
    listed, inside = set(), False                               # the memo's "**Not in scope**" list
    for line in d["memo"].splitlines():
        if line.strip() == "**Not in scope**":
            inside = True
            continue
        if inside and line.startswith("## "):
            break
        m = re.match(r"^-\s*(R-\d+):\s*\S.*?:\s*\S", line) if inside else None
        if m:
            listed.add(m.group(1))
    for rid, v in summary.items():
        if v["label"].strip().lower() not in HIGH or rid in approved:
            continue
        dec = decisions.get(rid, {})
        if dec.get("decision") == "reject" and dec.get("comment"):
            continue
        if rid in listed:
            continue
        fails.append(f"{rid} is rated {v['label']} but is not in scope, not rejected with a comment, "
                     f"and not listed under **Not in scope** in planning-memo.md")


def check_challenges(d, fails):
    """Check 4. Return (n_challenges: int, open_rows: list of challenge numbers)."""
    path = d["challenges_path"]
    if not path.exists():
        fails.append("challenges.md missing")
        return 0, []
    rows = table_rows(read(path), r"\d+")
    if not rows:
        fails.append("challenges.md has no challenge rows")
    open_rows = []
    for c in rows:
        n = c[0]
        if len(c) < 8:
            fails.append(f"challenge #{n}: row has {len(c)} cells, expected 8 (# | Type | Risk | Challenge | Evidence | Ask | Response | Status)")
            open_rows.append(n)
            continue
        if not EVIDENCE.search(c[4]):
            fails.append(f"challenge #{n}: Evidence cites no rule, metric path, history, test or control ID: {c[4][:60]!r}")
        status = c[7].strip().strip("*_`").strip().lower()
        if status not in CLOSED:
            fails.append(f"challenge #{n}: Status is {c[7].strip() or 'blank'!r}, not resolved, declined or for the auditor")
            open_rows.append(n)
    return len(rows), open_rows


# Provided: orchestration and the output format ---------------------------------
def main():
    d, fails = load(), []
    if not d["plan"]:
        fails.append("audit-plan.json missing")
    cited, not_tested = check_rules_accounted(d, fails)
    summary, decisions, approved, planned = check_scope(d, fails)
    check_high_risks(d, summary, decisions, approved, fails)
    n_ch, open_rows = check_challenges(d, fails)
    rules = d["rules"]
    for f in fails:
        print("FAIL ", f)
    print(f"SUMMARY trace: rules={len(rules)} rules_cited={len([x for x in rules if x in cited])} "
          f"rules_not_tested={len([x for x in rules if x not in cited and not_tested.get(x)])} "
          f"approved_in_scope={len(approved)} planned={len(planned)} "
          f"high_risks={len([1 for v in summary.values() if v['label'].lower() in HIGH])} "
          f"challenges={n_ch} open={len(open_rows)} failures={len(fails)}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
