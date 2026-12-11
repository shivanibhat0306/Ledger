"""Derive thresholds and named rules from outputs/rules.json. No threshold figure is typed here."""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RULES = ROOT / "outputs" / "rules.json"
BOUND_TYPES = ("threshold", "approver", "anti-avoidance")
COMP_RE = re.compile(r"quote|tender", re.I)
CDP_NOTICE_RE = re.compile(r"contract notice|CDP", re.I)


class InputError(Exception):
    pass


def num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def load_rules():
    if not RULES.exists():
        raise InputError("outputs/rules.json is absent")
    r = json.loads(RULES.read_text(encoding="utf-8"))
    return r


def derive(r):
    rules = r.get("rules") or []
    cands = {}  # value -> list of (rule_id, side, inclusive_above, comp)
    for x in rules:
        if x.get("type") not in BOUND_TYPES:
            continue
        comp = bool(COMP_RE.search(x.get("required_action") or ""))
        if num(x.get("threshold_low")):
            cands.setdefault(float(x["threshold_low"]), []).append(
                (x["rule_id"], "low", bool(x.get("threshold_low_inclusive")), comp))
        if num(x.get("threshold_high")):
            cands.setdefault(float(x["threshold_high"]), []).append(
                (x["rule_id"], "high", not bool(x.get("threshold_high_inclusive")), comp))
    if not cands:
        raise InputError("rules.json has no numeric thresholds")
    thresholds, limitations = [], []
    for v in sorted(cands):
        c = cands[v]
        comp_lows = [e for e in c if e[1] == "low" and e[3]]
        lows = [e for e in c if e[1] == "low"]
        src = comp_lows or lows or c
        incl_vals = {e[2] for e in src}
        inclusive = sorted(incl_vals)[-1] if len(incl_vals) == 1 else any(e[2] for e in src)
        all_vals = {e[2] for e in c}
        if len(all_vals) > 1:
            limitations.append(
                f"Rules disagree on whether a payment exactly at {v:g} reaches the band above: "
                + ", ".join(f"{e[0]}({e[1]}: {'above' if e[2] else 'below'})" for e in c)
                + f"; taken as inclusive={inclusive} from "
                + ("the lower bounds of competition-triggering rules" if comp_lows else "the lower bounds" if lows else "all bounds") + ".")
        thresholds.append({
            "value": v, "inclusive": inclusive,
            "competition_triggering": any(e[3] for e in c),
            "rule_ids": sorted({e[0] for e in c}, key=lambda s: int(s.split("-")[1])),
        })
    params = r.get("parameters") or {}
    nulls = {}
    for k, p in params.items():
        if isinstance(p, dict) and p.get("value") is None:
            refs = [x["rule_id"] for x in rules
                    if k in json.dumps({kk: vv for kk, vv in x.items() if kk != "verbatim_quote"})]
            nulls[k] = refs
    # named rules, by text
    named = {}
    pub = []
    for x in rules:
        txt = (x.get("required_action") or "") + " " + (x.get("condition") or "")
        if re.search(r"contract notice", txt, re.I) and re.search(r"CDP", txt, re.I) or \
           re.search(r"publish a contract notice|contract notice on the CDP", txt, re.I):
            b = [float(x[k]) for k in ("threshold_low", "threshold_high") if num(x.get(k))]
            if b:
                pub.append((min(b), x["rule_id"]))
    if pub:
        v, rid = min(pub)
        named["publication_threshold"] = {"value": v, "rule_ids": sorted({p[1] for p in pub if p[0] == v})}
    for key, pat in (("extension_rule", r"extension"), ("variation_rule", r"variation")):
        ids = [x["rule_id"] for x in rules if re.search(pat, x.get("condition") or "", re.I)]
        if ids:
            named[key] = {"rule_ids": ids}
    ids = [x["rule_id"] for x in rules if x.get("type") == "anti-avoidance"]
    if ids:
        named["splitting_rule"] = {"rule_ids": ids}
    return thresholds, nulls, named, limitations


if __name__ == "__main__":
    try:
        t, n, nm, lim = derive(load_rules())
    except InputError as e:
        print("STOP:", e); sys.exit(1)
    for x in t:
        print("T", x)
    print("NULL", n)
    print("NAMED", nm)
    for l in lim:
        print("LIM", l)
