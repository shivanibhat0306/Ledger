"""Risk indicators over the cleaned spend. Writes outputs/analytics.json and per-test CSVs in
outputs/analytics-full/. Thresholds come only from outputs/rules.json (via rules_util).
These are indicators to investigate, not findings."""
import difflib, json, re, sys
from datetime import datetime, timedelta
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rules_util import load_rules, derive, InputError  # noqa: E402

# ---- method parameters (not thresholds) -------------------------------------------------
BAND_LOW = 0.9            # below-T band starts at BAND_LOW * T
BAND_HIGH = 1.1           # comparator band ends at BAND_HIGH * T
BASELINE_LOW = 0.8        # baseline band [BASELINE_LOW*T, BAND_LOW*T): same width, just below
SPLIT_WINDOW_DAYS = 30
DUP_WINDOW_DAYS = 7
AWARD_RATIO_FLAG = 1.25
NEAR_RATIO = 0.85
TOP_N = 20
ROW_IDS_IN_TOP = 10
AMOUNT_FILTER = "Net amount > 0"
GENERIC_TOKENS = {"AND", "OF", "SERVICES", "SERVICE", "CARE", "GROUP", "HOLDINGS", "COMPANY", "SOLUTIONS",
                  "HEALTHCARE", "HEALTH", "TRUST", "SUPPORT", "HOMES", "HOME", "LIVING", "COUNCIL", "SCHOOL",
                  "TRAVEL", "TRANSPORT", "CONSULTANCY", "MANAGEMENT", "INTERNATIONAL", "ASSOCIATES", "CONSTRUCTION",
                  "BERKSHIRE", "WEST", "NEWBURY", "SYSTEMS", "TECHNOLOGIES", "PARTNERSHIP", "CENTRE", "NETWORK"}
CAVEAT = "A missing contract notice is a prompt to check the council's register, never evidence of off-contract spend."

ROOT = Path(__file__).resolve().parents[1]
FULL = ROOT / "outputs" / "analytics-full"
OUTJ = ROOT / "outputs" / "analytics.json"
PLACEMENT = "care_or_education_placement"


def stop(msg):
    print("STOP:", msg)
    sys.exit(2)


def r2(x):
    return round(float(x), 2)


def tkey(v):
    return f"T{int(v)}" if float(v).is_integer() else f"T{v}"


def reaches(amount, T, inclusive):
    return amount >= T if inclusive else amount > T


def main():
    try:
        rules = load_rules()
        thresholds, nulls, named, rule_lims = derive(rules)
    except InputError as e:
        stop(str(e))
    if not (FULL / "spend-clean.csv").exists():
        stop("spend-clean.csv missing: run scripts/clean.py first")
    log = json.loads((FULL / "cleaning-log.json").read_text(encoding="utf-8"))
    sp = pd.read_csv(FULL / "spend-clean.csv", dtype={"supplier_norm": str})
    sp["pay_date"] = pd.to_datetime(sp["pay_date"])
    excl = pd.read_csv(FULL / "spend-excluded.csv")
    pos = sp[sp["Net amount"] > 0].copy()

    months = int(sp["pay_date"].dt.to_period("M").nunique())
    factor = 12 / months
    all_dates = pd.concat([sp["pay_date"], pd.to_datetime(excl["pay_date"])])
    window_start = all_dates.min()
    skipped, tests = [], {}

    def skip(test, reason, tier=False):
        skipped.append({"test": test, "reason": reason})
        if not tier:
            tests[test] = {"skipped": True, "reason": reason}

    comp = [t for t in thresholds if t["competition_triggering"]]
    null_threshold_reason = ("parameter(s) " + ", ".join(k for k in nulls) +
                             " are null in rules.json (statutory 'Threshold' not supplied); tiers at that threshold "
                             "are skipped, never filled from memory")
    null_rule_ids = sorted({r for v in nulls.values() for r in v}, key=lambda s: int(s.split("-")[1]))

    # ---- 1. threshold_clustering ------------------------------------------------------
    rows_out, by_t = [], {}
    for t in thresholds:
        T, inc = t["value"], t["inclusive"]
        a = pos["Net amount"]
        below = (a >= BAND_LOW * T) & ((a < T) if inc else (a <= T))
        compar = ((a >= T) if inc else (a > T)) & (a < BAND_HIGH * T)
        base = (a >= BASELINE_LOW * T) & (a < BAND_LOW * T)
        b = pos[below]
        n = len(pos)
        top_sup = b["supplier_norm"].value_counts()
        tag_split = {tg: {"rows": int((b["tag"] == tg).sum()), "gbp": r2(b.loc[b["tag"] == tg, "Net amount"].sum())}
                     for tg in sorted(pos["tag"].unique())}
        by_t[tkey(T)] = {
            "threshold": T, "inclusive": inc, "rule_ids": t["rule_ids"],
            "below_band": f"[{BAND_LOW}T, T)" if inc else f"[{BAND_LOW}T, T]",
            "below_count": int(below.sum()), "below_gbp": r2(b["Net amount"].sum()),
            "comparator_band": f"[T, {BAND_HIGH}T)" if inc else f"(T, {BAND_HIGH}T)",
            "comparator_count": int(compar.sum()),
            "baseline_band": f"[{BASELINE_LOW}T, {BAND_LOW}T)",
            "baseline_count": int(base.sum()),
            "below_share": (below.sum() / n) if n else 0.0,
            "comparator_share": (compar.sum() / n) if n else 0.0,
            "baseline_share": (base.sum() / n) if n else 0.0,
            "below_to_comparator_ratio": (float(below.sum()) / float(compar.sum())) if compar.sum() else None,
            "below_to_baseline_ratio": (float(below.sum()) / float(base.sum())) if base.sum() else None,
            "top_supplier_rows": int(top_sup.iloc[0]) if len(top_sup) else 0,
            "top_supplier_share": float(top_sup.iloc[0] / len(b)) if len(b) else 0.0,
            "distinct_suppliers": int(b["supplier_norm"].nunique()),
            "general_procurement_count": int((b["tag"] == "general_procurement").sum()),
            "tag_split": tag_split,
        }
        o = b.copy()
        o.insert(0, "threshold", T)
        rows_out.append(o)
    tc = pd.concat(rows_out) if rows_out else pos.head(0)
    tc_out = tc.assign(pay_date=tc["pay_date"].dt.strftime("%Y-%m-%d"))
    tc_out.to_csv(FULL / "threshold-clustering.csv", index=False)
    top = tc.sort_values("Net amount", ascending=False).head(TOP_N)
    tests["threshold_clustering"] = {
        "skipped": False,
        "parameters": {"thresholds": [{"value": t["value"], "inclusive": t["inclusive"]} for t in thresholds],
                       "band_low": BAND_LOW, "band_high": BAND_HIGH, "baseline_low": BASELINE_LOW,
                       "baseline": "share of all payments in the same-width band [baseline_low*T, band_low*T)",
                       "amount_filter": AMOUNT_FILTER},
        "rule_ids": sorted({r for t in thresholds for r in t["rule_ids"]}, key=lambda s: int(s.split("-")[1])),
        "payments_considered": len(pos), "rows_flagged": len(tc), "gbp_flagged": r2(tc["Net amount"].sum()),
        "by_threshold": by_t,
        "top20": [{"row_id": r["row_id"], "threshold": r["threshold"], "amount": r2(r["Net amount"]),
                   "supplier_norm": r["supplier_norm"], "tag": r["tag"]} for _, r in top.iterrows()],
        "file": "outputs/analytics-full/threshold-clustering.csv",
    }
    skip("threshold_clustering:Threshold", null_threshold_reason, tier=True)

    # ---- 2. split_purchases -------------------------------------------------------------
    split_rule = named.get("splitting_rule", {}).get("rule_ids", [])
    if not comp:
        skip("split_purchases", "no competition-triggering threshold in rules.json")
    else:
        wins, wrows, by_t = [], [], {}
        wid = 0
        for t in comp:
            T, inc = t["value"], t["inclusive"]
            cand = pos[~reaches(pos["Net amount"], T, inc)].sort_values(["supplier_norm", "pay_date", "row_id"])
            n_win = 0
            for sup, g in cand.groupby("supplier_norm", sort=False):
                if len(g) < 2:
                    continue
                dates = g["pay_date"].tolist()
                i = 0
                while i < len(g):
                    j = i
                    while j + 1 < len(g) and (dates[j + 1] - dates[i]).days <= SPLIT_WINDOW_DAYS:
                        j += 1
                    w = g.iloc[i:j + 1]
                    if len(w) >= 2 and reaches(w["Net amount"].sum(), T, inc):
                        wid += 1
                        n_win += 1
                        dom = w.groupby("tag")["Net amount"].sum().idxmax()
                        wins.append({"window_id": f"SW-{wid:05d}", "threshold": T, "supplier_norm": sup,
                                     "supplier_name": w["Supplier name"].iloc[0],
                                     "start_date": w["pay_date"].min().strftime("%Y-%m-%d"),
                                     "end_date": w["pay_date"].max().strftime("%Y-%m-%d"),
                                     "window_total": r2(w["Net amount"].sum()), "n_payments": len(w),
                                     "max_payment": r2(w["Net amount"].max()), "dominant_tag": dom,
                                     "row_ids": ";".join(w["row_id"])})
                        for _, r in w.iterrows():
                            wrows.append({"window_id": f"SW-{wid:05d}", "row_id": r["row_id"], "threshold": T,
                                          "supplier_norm": sup, "pay_date": r["pay_date"].strftime("%Y-%m-%d"),
                                          "Net amount": r["Net amount"], "tag": r["tag"]})
                        i = j + 1
                    else:
                        i += 1
        W = pd.DataFrame(wins, columns=["window_id", "threshold", "supplier_norm", "supplier_name", "start_date",
                                        "end_date", "window_total", "n_payments", "max_payment", "dominant_tag", "row_ids"])
        R = pd.DataFrame(wrows, columns=["window_id", "row_id", "threshold", "supplier_norm", "pay_date", "Net amount", "tag"])
        W.to_csv(FULL / "split-purchases-windows.csv", index=False)
        R.to_csv(FULL / "split-purchases-rows.csv", index=False)
        for t in comp:
            w = W[W["threshold"] == t["value"]]
            gp, pl = w[w["dominant_tag"] == "general_procurement"], w[w["dominant_tag"] == PLACEMENT]
            ot = w[~w["dominant_tag"].isin(["general_procurement", PLACEMENT])]
            by_t[tkey(t["value"])] = {
                "threshold": t["value"], "inclusive": t["inclusive"], "rule_ids": t["rule_ids"],
                "windows": len(w), "rows": int(w["n_payments"].sum()), "gbp": r2(w["window_total"].sum()),
                "general_procurement": {"windows": len(gp), "rows": int(gp["n_payments"].sum()), "gbp": r2(gp["window_total"].sum()),
                                        "suppliers": int(gp["supplier_norm"].nunique())},
                "placements": {"windows": len(pl), "rows": int(pl["n_payments"].sum()), "gbp": r2(pl["window_total"].sum())},
                "other_tags": {"windows": len(ot), "rows": int(ot["n_payments"].sum()), "gbp": r2(ot["window_total"].sum())},
            }
        gpw = W[W["dominant_tag"] == "general_procurement"].sort_values("window_total", ascending=False).head(TOP_N)
        tests["split_purchases"] = {
            "skipped": False,
            "parameters": {"thresholds": [{"value": t["value"], "inclusive": t["inclusive"]} for t in comp],
                           "window_days": SPLIT_WINDOW_DAYS, "window_rule": "pay_date of last minus first <= window_days",
                           "min_payments": 2, "every_payment": "below T (does not reach T given inclusivity)",
                           "window_total": "reaches T (>= T when inclusive, > T otherwise)",
                           "dedupe": "greedy non-overlapping windows per supplier per T; a payment counts in one window per T",
                           "excludes": "redacted suppliers (excluded in cleaning)", "headline_tag": "general_procurement",
                           "amount_filter": AMOUNT_FILTER},
            "rule_ids": sorted(set(split_rule) | {r for t in comp for r in t["rule_ids"]}, key=lambda s: int(s.split("-")[1])),
            "totals_note": "windows and gbp below are summed across thresholds; a payment can sit in one window per T, so per-T figures in by_threshold are the ones to cite",
            "windows": len(W), "gbp": r2(W["window_total"].sum()),
            "headline_general_procurement_windows": int((W["dominant_tag"] == "general_procurement").sum()),
            "headline_general_procurement_gbp": r2(W.loc[W["dominant_tag"] == "general_procurement", "window_total"].sum()),
            "by_threshold": by_t,
            "top20": [{"window_id": r["window_id"], "threshold": r["threshold"], "supplier_norm": r["supplier_norm"],
                       "window_total": r["window_total"], "n_payments": int(r["n_payments"]),
                       "row_ids": r["row_ids"].split(";")} for _, r in gpw.iterrows()],
            "files": ["outputs/analytics-full/split-purchases-windows.csv", "outputs/analytics-full/split-purchases-rows.csv"],
        }
        if not split_rule:
            skipped.append({"test": "split_purchases:splitting_rule", "reason": "no anti-avoidance rule found in rules.json"})
        skip("split_purchases:Threshold", null_threshold_reason, tier=True)

    # ---- supplier aggregation (shared) -------------------------------------------------
    def dominant(g):
        return g.groupby("tag")["Net amount"].sum().idxmax()
    agg = pos.groupby("supplier_norm").agg(total_gbp=("Net amount", "sum"), n_payments=("row_id", "size"),
                                           supplier_name=("Supplier name", "first"),
                                           row_ids=("row_id", lambda s: ";".join(s)))
    agg["dominant_tag"] = pos.groupby("supplier_norm").apply(dominant, include_groups=False)
    agg["annualised_estimate"] = agg["total_gbp"] * factor
    agg = agg.reset_index()

    # ---- notices + matching ------------------------------------------------------------
    notices_present = (ROOT / "data" / "contracts.csv").exists() and (FULL / "notices-clean.csv").exists()
    notices = None
    if notices_present:
        notices = pd.read_csv(FULL / "notices-clean.csv", dtype={"supplier_norm": str, "companies_house": str})
        notices["supplier_norm"] = notices["supplier_norm"].fillna("")
        notices = notices[notices["supplier_norm"] != ""]
        nnorms = sorted(set(notices["supplier_norm"]))

        def toks(s):
            return {x for x in s.split() if len(x) >= 4 and x not in GENERIC_TOKENS and not x.isdigit()}

        def match(s):
            if s in nnorms:
                return "exact", s, 1.0
            best, score = None, 0.0
            for n in nnorms:
                r = difflib.SequenceMatcher(None, s, n).ratio()
                if r > score:
                    best, score = n, r
            if score >= NEAR_RATIO:
                return "near_ratio", best, score
            ts = toks(s)
            for n in nnorms:
                tn = toks(n)
                if ts and tn and (ts <= tn or tn <= ts):
                    return "near_contain", n, difflib.SequenceMatcher(None, s, n).ratio()
            return "none", best, score

    # ---- 3. high_value_suppliers -------------------------------------------------------
    hv_T = min(comp, key=lambda t: t["value"]) if comp else None
    if hv_T is None:
        skip("high_value_suppliers", "no competition-triggering threshold in rules.json")
        hv = agg.head(0)
    else:
        hv = agg[reaches(agg["annualised_estimate"], hv_T["value"], hv_T["inclusive"])].copy()
        if notices is not None:
            m = hv["supplier_norm"].map(match)
            hv["match_class"] = [x[0] for x in m]
            hv["match_candidate"] = [x[1] if x[0] != "exact" else x[1] for x in m]
            hv["match_score"] = [round(x[2], 4) for x in m]
        else:
            hv["match_class"] = ""
        hv = hv.sort_values("annualised_estimate", ascending=False)
        hv.to_csv(FULL / "high-value-suppliers.csv", index=False)
        tops = hv.head(TOP_N)
        tests["high_value_suppliers"] = {
            "skipped": False,
            "parameters": {"threshold": hv_T["value"], "inclusive": hv_T["inclusive"],
                           "basis": "lowest competition-triggering threshold",
                           "annualised_estimate": f"total x 12 / months_covered (factor {factor}); an estimate",
                           "amount_filter": AMOUNT_FILTER},
            "rule_ids": hv_T["rule_ids"],
            "suppliers": len(hv), "total_gbp": r2(hv["total_gbp"].sum()),
            "annualised_estimate": r2(hv["annualised_estimate"].sum()),
            "by_dominant_tag": {tg: {"suppliers": int((hv["dominant_tag"] == tg).sum()),
                                     "total_gbp": r2(hv.loc[hv["dominant_tag"] == tg, "total_gbp"].sum())}
                                for tg in sorted(hv["dominant_tag"].unique())},
            "top20": [{"supplier_norm": r["supplier_norm"], "total_gbp": r2(r["total_gbp"]),
                       "annualised_estimate": r2(r["annualised_estimate"]), "dominant_tag": r["dominant_tag"],
                       "n_payments": int(r["n_payments"]), "row_ids": r["row_ids"].split(";")[:ROW_IDS_IN_TOP],
                       "row_ids_truncated": int(r["n_payments"]) > ROW_IDS_IN_TOP} for _, r in tops.iterrows()],
            "file": "outputs/analytics-full/high-value-suppliers.csv",
        }

    # ---- 4. off_contract ---------------------------------------------------------------
    pub = named.get("publication_threshold")
    matching = {}
    if notices is None:
        skip("off_contract", "contracts.csv absent")
    elif pub is None:
        skip("off_contract", "no publication-threshold rule (contract notice on the CDP) with a numeric bound in rules.json")
    elif hv_T is None:
        skip("off_contract", "high_value_suppliers did not run")
    else:
        pub_inc = next((t["inclusive"] for t in thresholds if t["value"] == pub["value"]), True)
        oc = hv[reaches(hv["annualised_estimate"], pub["value"], pub_inc)].copy()
        oc.to_csv(FULL / "off-contract.csv", index=False)
        for cl in ("exact", "near_ratio", "near_contain", "none"):
            s = oc[oc["match_class"] == cl]
            matching[cl] = {"suppliers": len(s), "total_gbp": r2(s["total_gbp"].sum()),
                            "annualised_estimate": r2(s["annualised_estimate"].sum())}
        matching.update({"population": "high-value suppliers whose annualised_estimate reaches the publication threshold",
                         "near_ratio_min": NEAR_RATIO,
                         "near_contain_rule": "all distinctive tokens (len>=4, not generic) of one name contained in the other",
                         "note": "near_ratio and near_contain are candidates for manual checking, never counted as matches"})
        nm = oc[oc["match_class"] != "exact"].sort_values("annualised_estimate", ascending=False)
        no = oc[oc["match_class"] == "none"]
        tests["off_contract"] = {
            "skipped": False,
            "parameters": {"publication_threshold": pub["value"], "inclusive": pub_inc,
                           "near_ratio_min": NEAR_RATIO, "notices_matched": "all council notices in contracts.csv",
                           "annualised_estimate": "total x 12 / months_covered; an estimate",
                           "amount_filter": AMOUNT_FILTER},
            "rule_ids": pub["rule_ids"],
            "suppliers_tested": len(oc), "exact_matched": int((oc["match_class"] == "exact").sum()),
            "no_exact_match": len(nm), "no_exact_match_total_gbp": r2(nm["total_gbp"].sum()),
            "no_exact_match_annualised_estimate": r2(nm["annualised_estimate"].sum()),
            "near_candidates": int(oc["match_class"].isin(["near_ratio", "near_contain"]).sum()),
            "none": len(no), "none_total_gbp": r2(no["total_gbp"].sum()),
            "caveat": CAVEAT,
            "top20": [{"supplier_norm": r["supplier_norm"], "match_class": r["match_class"],
                       "annualised_estimate": r2(r["annualised_estimate"]), "dominant_tag": r["dominant_tag"],
                       "row_ids": r["row_ids"].split(";")[:ROW_IDS_IN_TOP]} for _, r in nm.head(TOP_N).iterrows()],
            "file": "outputs/analytics-full/off-contract.csv",
        }

    # ---- 5. duplicates -----------------------------------------------------------------
    d = pos.copy()
    d["pence"] = (d["Net amount"] * 100).round().astype("int64")
    groups, grow = [], []
    gid = 0
    for (sup, p), g in d.groupby(["supplier_norm", "pence"]):
        if len(g) < 2:
            continue
        for ts, gg in g.groupby("Date"):
            if len(gg) >= 2:
                gid += 1
                groups.append(("same_timestamp", gid, sup, p, gg))
        u = g.sort_values(["pay_date", "Date"]).drop_duplicates("Date")
        dates = u["pay_date"].tolist()
        i = 0
        while i < len(u):
            j = i
            while j + 1 < len(u) and (dates[j + 1] - dates[i]).days <= DUP_WINDOW_DAYS:
                j += 1
            if j > i:
                stamps = set(u.iloc[i:j + 1]["Date"])
                gid += 1
                groups.append(("different_time", gid, sup, p, g[g["Date"].isin(stamps)].sort_values("pay_date")))
                i = j + 1
            else:
                i += 1
    G, GR = [], []
    for tier, k, sup, p, gg in groups:
        dom = gg["tag"].mode().iloc[0]
        G.append({"group_id": f"DG-{k:05d}", "tier": tier, "supplier_norm": sup, "supplier_name": gg["Supplier name"].iloc[0],
                  "amount": p / 100, "n_payments": len(gg), "potential_excess_gbp": r2(p / 100 * (len(gg) - 1)),
                  "date_min": gg["pay_date"].min().strftime("%Y-%m-%d"), "date_max": gg["pay_date"].max().strftime("%Y-%m-%d"),
                  "tag": dom, "row_ids": ";".join(gg["row_id"])})
        for _, r in gg.iterrows():
            GR.append({"group_id": f"DG-{k:05d}", "tier": tier, "row_id": r["row_id"], "supplier_norm": sup,
                       "pay_date": r["pay_date"].strftime("%Y-%m-%d"), "Date": r["Date"], "Net amount": r["Net amount"], "tag": r["tag"]})
    G = pd.DataFrame(G, columns=["group_id", "tier", "supplier_norm", "supplier_name", "amount", "n_payments",
                                 "potential_excess_gbp", "date_min", "date_max", "tag", "row_ids"])
    pd.DataFrame(GR, columns=["group_id", "tier", "row_id", "supplier_norm", "pay_date", "Date", "Net amount", "tag"]).to_csv(
        FULL / "duplicates-rows.csv", index=False)
    G.to_csv(FULL / "duplicates-groups.csv", index=False)

    def tier_block(tn):
        s = G[G["tier"] == tn]
        gp = s[s["tag"] == "general_procurement"]
        return {"groups": len(s), "rows": int(s["n_payments"].sum()),
                "gbp_total": r2((s["amount"] * s["n_payments"]).sum()), "potential_excess_gbp": r2(s["potential_excess_gbp"].sum()),
                "general_procurement_groups": len(gp), "general_procurement_potential_excess_gbp": r2(gp["potential_excess_gbp"].sum()),
                "placement_groups": int((s["tag"] == PLACEMENT).sum())}
    topd = G.sort_values("potential_excess_gbp", ascending=False).head(TOP_N)
    tests["duplicates"] = {
        "skipped": False,
        "parameters": {"window_days": DUP_WINDOW_DAYS, "match": "same supplier_norm and same amount to the penny",
                       "same_timestamp": "identical Date (payment-run timestamp)",
                       "different_time": "distinct timestamps whose pay_date lies within window_days of the cluster's first",
                       "excludes": "redacted suppliers (excluded in cleaning)", "amount_filter": AMOUNT_FILTER},
        "rule_ids": [],
        "same_timestamp": tier_block("same_timestamp"), "different_time": tier_block("different_time"),
        "top20": [{"group_id": r["group_id"], "tier": r["tier"], "supplier_norm": r["supplier_norm"], "amount": r["amount"],
                   "n_payments": int(r["n_payments"]), "row_ids": r["row_ids"].split(";")} for _, r in topd.iterrows()],
        "files": ["outputs/analytics-full/duplicates-groups.csv", "outputs/analytics-full/duplicates-rows.csv"],
    }

    # ---- 6. expired_notice_spend -------------------------------------------------------
    ext = named.get("extension_rule", {}).get("rule_ids", [])
    if notices is None:
        skip("expired_notice_spend", "contracts.csv absent")
    elif not ext:
        skip("expired_notice_spend", "no extension rule found in rules.json")
    else:
        ws = window_start.strftime("%Y-%m-%d")
        ex = []
        for _, r in agg[agg["supplier_norm"].isin(set(notices["supplier_norm"]))].iterrows():
            nn = notices[notices["supplier_norm"] == r["supplier_norm"]]
            ends = nn["end_date"]
            if ends.isna().any() or not (ends < ws).all():
                continue
            ex.append({**{k: r[k] for k in ("supplier_norm", "supplier_name", "total_gbp", "annualised_estimate",
                                             "n_payments", "dominant_tag", "row_ids")},
                       "latest_end_date": ends.max(), "notice_ids": ";".join(sorted(set(nn["notice_id"])))})
        E = pd.DataFrame(ex, columns=["supplier_norm", "supplier_name", "total_gbp", "annualised_estimate", "n_payments",
                                      "dominant_tag", "row_ids", "latest_end_date", "notice_ids"]).sort_values("annualised_estimate", ascending=False)
        E.to_csv(FULL / "expired-notice-spend.csv", index=False)
        tests["expired_notice_spend"] = {
            "skipped": False,
            "parameters": {"window_start": ws, "condition": "exact supplier_norm match; every notice end_date before window_start",
                           "annualised_estimate": "total x 12 / months_covered; an estimate", "amount_filter": AMOUNT_FILTER},
            "rule_ids": ext,
            "suppliers": len(E), "total_gbp": r2(E["total_gbp"].sum()), "annualised_estimate": r2(E["annualised_estimate"].sum()),
            "caveat": CAVEAT + " An extension may exist that Contracts Finder does not show.",
            "top20": [{"supplier_norm": r["supplier_norm"], "total_gbp": r2(r["total_gbp"]), "latest_end_date": r["latest_end_date"],
                       "notice_ids": r["notice_ids"].split(";"), "row_ids": r["row_ids"].split(";")[:ROW_IDS_IN_TOP]}
                      for _, r in E.head(TOP_N).iterrows()],
            "file": "outputs/analytics-full/expired-notice-spend.csv",
        }

    # ---- 7. spend_vs_award -------------------------------------------------------------
    var = named.get("variation_rule", {}).get("rule_ids", [])
    if notices is None:
        skip("spend_vs_award", "contracts.csv absent")
    elif not var:
        skip("spend_vs_award", "no variation rule found in rules.json")
    else:
        live = notices[notices["active_in_window"].astype(str) == "True"]
        out, no_dates = [], 0
        for _, r in agg.iterrows():
            nn = live[live["supplier_norm"] == r["supplier_norm"]]
            if nn["notice_id"].nunique() != 1:
                continue
            x = nn.iloc[0]
            if int(x["n_suppliers_on_notice"]) != 1 or not (pd.notna(x["awarded_value"]) and x["awarded_value"] > 0):
                continue
            if pd.isna(x["start_date"]) or pd.isna(x["end_date"]):
                no_dates += 1
                continue
            years = (pd.Timestamp(x["end_date"]) - pd.Timestamp(x["start_date"])).days / 365.25
            if years <= 0:
                no_dates += 1
                continue
            rate = x["awarded_value"] / years
            ratio = r["annualised_estimate"] / rate
            out.append({"supplier_norm": r["supplier_norm"], "supplier_name": r["supplier_name"], "notice_id": x["notice_id"],
                        "awarded_value": x["awarded_value"], "start_date": x["start_date"], "end_date": x["end_date"],
                        "duration_years": years, "award_annual_rate": rate, "total_gbp": r["total_gbp"],
                        "annualised_estimate": r["annualised_estimate"], "ratio": ratio,
                        "flagged": ratio >= AWARD_RATIO_FLAG, "n_payments": r["n_payments"], "row_ids": r["row_ids"]})
        S = pd.DataFrame(out, columns=["supplier_norm", "supplier_name", "notice_id", "awarded_value", "start_date", "end_date",
                                       "duration_years", "award_annual_rate", "total_gbp", "annualised_estimate", "ratio",
                                       "flagged", "n_payments", "row_ids"]).sort_values("ratio", ascending=False)
        S.to_csv(FULL / "spend-vs-award.csv", index=False)
        F = S[S["flagged"]]
        tests["spend_vs_award"] = {
            "skipped": False,
            "parameters": {"ratio_flag": AWARD_RATIO_FLAG, "eligibility": "exact match to exactly one live single-supplier notice with award > 0",
                           "award_annual_rate": "awarded_value / ((end_date - start_date) days / 365.25)",
                           "annualised_estimate": "total x 12 / months_covered; an estimate", "amount_filter": AMOUNT_FILTER},
            "rule_ids": var,
            "suppliers_compared": len(S), "skipped_no_dates": no_dates, "flagged": len(F),
            "flagged_total_gbp": r2(F["total_gbp"].sum()), "flagged_annualised_estimate": r2(F["annualised_estimate"].sum()),
            "caveat": "The ratio compares an annualised estimate of three-month spend to an average award rate; a variation, extension or uneven profile can explain it.",
            "top20": [{"supplier_norm": r["supplier_norm"], "notice_id": r["notice_id"], "ratio": float(r["ratio"]),
                       "annualised_estimate": r2(r["annualised_estimate"]), "award_annual_rate": r2(r["award_annual_rate"]),
                       "flagged": bool(r["flagged"]), "row_ids": r["row_ids"].split(";")[:ROW_IDS_IN_TOP]}
                      for _, r in S.head(TOP_N).iterrows()],
            "file": "outputs/analytics-full/spend-vs-award.csv",
        }

    # ---- population ------------------------------------------------------------------
    nl = log.get("notices", {})
    pub_spend = [x for x in rules["rules"] if re.search(r"publish expenditure", x.get("required_action") or "", re.I)
                 and isinstance(x.get("threshold_low"), (int, float))]
    if not pub_spend:
        stop("no spend-publication rule with a numeric bound in rules.json")
    pub_spend_T = min(float(x["threshold_low"]) for x in pub_spend)
    pub_spend_ids = [x["rule_id"] for x in pub_spend]
    out = {
        "generated_at": datetime.now().isoformat(timespec="seconds"),
        "scripts": ["scripts/clean.py", "scripts/rules_util.py", "scripts/analyse.py", "scripts/selfcheck.py"],
        "population": {
            "files": sorted(log["workbooks"].keys()), "rows_raw": int(log["rows_raw"]), "rows_after_exclusions": len(sp),
            "date_min": all_dates.min().strftime("%Y-%m-%d"), "date_max": all_dates.max().strftime("%Y-%m-%d"),
            "months_covered": months, "annualisation_factor": factor, "total_gbp": r2(sp["Net amount"].sum()),
            "excluded": {k: {"rows": v["rows"], "gbp": v["gbp"], "reason": v["reason"]} for k, v in log["exclusions"].items()},
            "tags": {k: {"rows": int((sp["tag"] == k).sum()), "gbp": r2(sp.loc[sp["tag"] == k, "Net amount"].sum())}
                     for k in log["tags"]["order_first_match_wins"]},
            "credits": {"rows": int((sp["Net amount"] < 0).sum()), "gbp": r2(sp.loc[sp["Net amount"] < 0, "Net amount"].sum())},
            "limitations": [
                f"The population is payments over £{pub_spend_T:,.0f} only (publication rule {', '.join(pub_spend_ids)}), "
                "so split-purchase and duplicate counts are lower bounds.",
                "Redacted suppliers (many payees) are excluded from every supplier-level test.",
                f"Annualised figures are estimates: total x 12 / months_covered, with months_covered = {months}.",
                "Every figure is a risk indicator to investigate, not a finding.",
                "Supplier grouping relies on name normalisation; the same payee spelled differently is not grouped.",
                f"The threshold {pub_spend_T:,.0f} is the spend-publication bound itself; its below-T band is empty by construction of the population.",
            ] + rule_lims,
        },
        "thresholds": thresholds,
        "null_parameters": {k: {"rule_ids": v} for k, v in nulls.items()},
        "named_rules": named,
        "skipped": skipped,
        "contracts": ({"contracts_present": True, "rows_read": nl.get("rows_read"), "organisation_filter": nl.get("organisation_filter"),
                       "kept_for_council": nl.get("kept_for_council"), "notice_supplier_rows": nl.get("notice_supplier_rows"),
                       "active_in_window_notices": nl.get("active_in_window_notices"), "window_start": nl.get("window_start"),
                       "warnings": nl.get("warnings", []), "caveat": CAVEAT,
                       "coverage_note": "Contracts Finder carries only awards above its publication threshold; it is a notice export, not a register."}
                      if notices is not None else {"contracts_present": False, "caveat": CAVEAT}),
        "matching": matching,
        "tests": tests,
    }
    OUTJ.write_text(json.dumps(out, indent=2, default=str), encoding="utf-8")
    print("wrote", OUTJ)
    print("months_covered", months, "factor", factor, "rows", len(sp))
    for k, v in tests.items():
        if v.get("skipped"):
            print(k, "SKIPPED", v["reason"])
    print("skipped entries:", len(skipped))


if __name__ == "__main__":
    main()
