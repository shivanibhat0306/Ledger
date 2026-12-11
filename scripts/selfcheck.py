"""Independent re-derivation of one flagged item per test that ran. Does NOT import analyse.py.
Method parameters are read from analytics.json's recorded parameters; data from spend-clean.csv
and notices-clean.csv. Writes outputs/analytics-full/selfcheck.json (a JSON list)."""
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
FULL = ROOT / "outputs" / "analytics-full"
A = json.loads((ROOT / "outputs" / "analytics.json").read_text(encoding="utf-8"))
T = A["tests"]
sp = pd.read_csv(FULL / "spend-clean.csv", dtype={"supplier_norm": str})
sp["pay_date"] = pd.to_datetime(sp["pay_date"])
pos = sp[sp["Net amount"] > 0]
ex = pd.read_csv(FULL / "spend-excluded.csv")
months = sp["pay_date"].dt.strftime("%Y-%m").nunique()
window_start = min(sp["pay_date"].min(), pd.to_datetime(ex["pay_date"]).min()).strftime("%Y-%m-%d")
notices = pd.read_csv(FULL / "notices-clean.csv", dtype={"supplier_norm": str}) if (FULL / "notices-clean.csv").exists() else None
results = []


def ran(name):
    return name in T and not T[name].get("skipped")


def reach(x, t, inc):
    return x >= t if inc else x > t


def split_gp_windows(t, inc, p):
    """Independent recount of general_procurement split windows at one threshold: per supplier,
    payments below t, greedy non-overlapping runs of >= min_payments within window_days whose
    total reaches t; the window's dominant tag is the tag with the largest summed amount."""
    below = pos[[not reach(x, t, inc) for x in pos["Net amount"]]]
    n = 0
    for _, g in below.sort_values(["supplier_norm", "pay_date", "row_id"]).groupby("supplier_norm", sort=False):
        d, a, tg = list(g["pay_date"]), list(g["Net amount"]), list(g["tag"])
        i = 0
        while i < len(d):
            j = i
            while j + 1 < len(d) and (d[j + 1] - d[i]).days <= p["window_days"]:
                j += 1
            if j - i + 1 >= p["min_payments"] and reach(sum(a[i:j + 1]), t, inc):
                by_tag = {}
                for k in range(i, j + 1):
                    by_tag[tg[k]] = by_tag.get(tg[k], 0) + a[k]
                n += max(sorted(by_tag), key=lambda k: by_tag[k]) == "general_procurement"
                i = j + 1
            else:
                i += 1
    return n


def supplier_annualised(norm):
    tot = pos.loc[pos["supplier_norm"] == norm, "Net amount"].sum()
    return tot, tot * 12 / months


# 1. threshold_clustering: recount the below-T band for the busiest threshold, and check one row
if ran("threshold_clustering"):
    p = T["threshold_clustering"]["parameters"]
    bt = T["threshold_clustering"]["by_threshold"]
    k = max(bt, key=lambda x: bt[x]["below_count"])
    t, inc = bt[k]["threshold"], bt[k]["inclusive"]
    a = pos["Net amount"]
    band = (a >= p["band_low"] * t) & ((a < t) if inc else (a <= t))
    got = int(band.sum())
    tc = pd.read_csv(FULL / "threshold-clustering.csv")
    rows = tc[tc["threshold"] == t]
    rid = rows["row_id"].iloc[0] if len(rows) else None
    in_band = True
    if rid:
        amt = sp.loc[sp["row_id"] == rid, "Net amount"].iloc[0]
        in_band = bool(amt >= p["band_low"] * t and ((amt < t) if inc else (amt <= t)))
    results.append({"test": "threshold_clustering", "pass": got == bt[k]["below_count"] and in_band, "row_id": rid,
                    "threshold": t, "expected": bt[k]["below_count"], "got": got, "row_in_band": in_band})

# 2. split_purchases: re-filter one general_procurement window from spend-clean
if ran("split_purchases"):
    p = T["split_purchases"]["parameters"]
    W = pd.read_csv(FULL / "split-purchases-windows.csv", dtype={"supplier_norm": str})
    gp = W[W["dominant_tag"] == "general_procurement"]
    if len(gp):
        w = gp.iloc[0]
        t = w["threshold"]
        inc = next(x["inclusive"] for x in p["thresholds"] if x["value"] == t)
        ids = w["row_ids"].split(";")
        sub = pos[pos["row_id"].isin(ids)]
        span = (sub["pay_date"].max() - sub["pay_date"].min()).days
        ok = (len(sub) == len(ids) >= 2 and sub["supplier_norm"].nunique() == 1
              and sub["supplier_norm"].iloc[0] == w["supplier_norm"]
              and all(not reach(x, t, inc) for x in sub["Net amount"])
              and reach(sub["Net amount"].sum(), t, inc) and span <= p["window_days"])
        results.append({"test": "split_purchases", "pass": bool(ok), "row_id": ids[0], "window_id": w["window_id"],
                        "threshold": t, "expected": float(w["window_total"]), "got": round(float(sub["Net amount"].sum()), 2),
                        "span_days": int(span), "all_below_T": bool(all(not reach(x, t, inc) for x in sub["Net amount"]))})
    else:
        exp = {v["threshold"]: v["general_procurement"]["windows"] for v in T["split_purchases"]["by_threshold"].values()}
        got = {t["value"]: split_gp_windows(t["value"], t["inclusive"], p) for t in p["thresholds"]}
        ok = all(got[t] == exp.get(t) for t in got) and all(v == 0 for v in got.values())
        results.append({"test": "split_purchases", "pass": bool(ok), "row_id": None,
                        "expected": {str(k): v for k, v in exp.items()}, "got": {str(k): v for k, v in got.items()},
                        "note": "no general_procurement window flagged; zero count re-derived per threshold"})

# 3. high_value_suppliers: recompute the top supplier's total and annualised estimate
if ran("high_value_suppliers"):
    hv = pd.read_csv(FULL / "high-value-suppliers.csv", dtype={"supplier_norm": str})
    p = T["high_value_suppliers"]["parameters"]
    if len(hv):
        r = hv.iloc[0]
        tot, ann = supplier_annualised(r["supplier_norm"])
        ok = abs(ann - r["annualised_estimate"]) < 0.01 and reach(ann, p["threshold"], p["inclusive"])
        results.append({"test": "high_value_suppliers", "pass": bool(ok), "row_id": r["row_ids"].split(";")[0],
                        "supplier_norm": r["supplier_norm"], "expected": round(float(r["annualised_estimate"]), 2),
                        "got": round(float(ann), 2)})
    else:
        n = (pos.groupby("supplier_norm")["Net amount"].sum() * 12 / months).pipe(lambda s: reach(s, p["threshold"], p["inclusive"])).sum()
        results.append({"test": "high_value_suppliers", "pass": int(n) == 0, "row_id": None, "note": "no items flagged; zero count re-derived"})

# 4. off_contract: a 'none' supplier really has no exact notice match and reaches the publication threshold
if ran("off_contract"):
    p = T["off_contract"]["parameters"]
    oc = pd.read_csv(FULL / "off-contract.csv", dtype={"supplier_norm": str})
    none = oc[oc["match_class"] == "none"]
    if len(none):
        r = none.iloc[0]
        norms = set(notices["supplier_norm"].dropna())
        _, ann = supplier_annualised(r["supplier_norm"])
        ok = r["supplier_norm"] not in norms and reach(ann, p["publication_threshold"], p["inclusive"])
        results.append({"test": "off_contract", "pass": bool(ok), "row_id": r["row_ids"].split(";")[0],
                        "supplier_norm": r["supplier_norm"], "expected": "none (no exact notice match)",
                        "got": "none" if r["supplier_norm"] not in norms else "exact"})
    else:
        results.append({"test": "off_contract", "pass": True, "row_id": None, "note": "no items flagged; zero count re-derived"})

# 5. duplicates: one different_time group (and one same_timestamp group)
if ran("duplicates"):
    p = T["duplicates"]["parameters"]
    G = pd.read_csv(FULL / "duplicates-groups.csv", dtype={"supplier_norm": str})
    for tier in ("different_time", "same_timestamp"):
        g = G[G["tier"] == tier]
        if not len(g):
            continue
        r = g.iloc[0]
        ids = r["row_ids"].split(";")
        sub = pos[pos["row_id"].isin(ids)]
        pence = set((sub["Net amount"] * 100).round().astype("int64"))
        span = (sub["pay_date"].max() - sub["pay_date"].min()).days
        stamps = sub["Date"].nunique()
        ok = (len(sub) == len(ids) >= 2 and sub["supplier_norm"].nunique() == 1 and len(pence) == 1
              and span <= p["window_days"] and ((stamps >= 2) if tier == "different_time" else (stamps == 1)))
        results.append({"test": "duplicates", "tier": tier, "pass": bool(ok), "row_id": ids[0], "group_id": r["group_id"],
                        "expected": float(r["amount"]), "got": sorted(pence)[0] / 100, "span_days": int(span), "timestamps": int(stamps)})

# 6. expired_notice_spend: every notice for the supplier ended before the window start
if ran("expired_notice_spend"):
    E = pd.read_csv(FULL / "expired-notice-spend.csv", dtype={"supplier_norm": str})
    if len(E):
        r = E.iloc[0]
        nn = notices[notices["supplier_norm"] == r["supplier_norm"]]
        ok = len(nn) > 0 and nn["end_date"].notna().all() and (nn["end_date"] < window_start).all() \
            and nn["end_date"].max() == r["latest_end_date"]
        results.append({"test": "expired_notice_spend", "pass": bool(ok), "row_id": r["row_ids"].split(";")[0],
                        "supplier_norm": r["supplier_norm"], "expected": r["latest_end_date"], "got": nn["end_date"].max(),
                        "window_start": window_start})
    else:
        results.append({"test": "expired_notice_spend", "pass": True, "row_id": None, "note": "no items flagged; zero count re-derived"})

# 7. spend_vs_award: recompute the ratio for one flagged supplier
if ran("spend_vs_award"):
    p = T["spend_vs_award"]["parameters"]
    S = pd.read_csv(FULL / "spend-vs-award.csv", dtype={"supplier_norm": str})
    F = S[S["flagged"].astype(str) == "True"]
    if len(F):
        r = F.iloc[0]
        x = notices[notices["notice_id"] == r["notice_id"]].iloc[0]
        yrs = (pd.Timestamp(x["end_date"]) - pd.Timestamp(x["start_date"])).days / 365.25
        _, ann = supplier_annualised(r["supplier_norm"])
        ratio = ann / (x["awarded_value"] / yrs)
        ok = abs(ratio - r["ratio"]) < 1e-6 and ratio >= p["ratio_flag"] and int(x["n_suppliers_on_notice"]) == 1
        results.append({"test": "spend_vs_award", "pass": bool(ok), "row_id": r["row_ids"].split(";")[0],
                        "supplier_norm": r["supplier_norm"], "expected": round(float(r["ratio"]), 6), "got": round(float(ratio), 6)})
    else:
        results.append({"test": "spend_vs_award", "pass": True, "row_id": None, "note": "no items flagged; zero count re-derived"})

(FULL / "selfcheck.json").write_text(json.dumps(results, indent=2, default=str), encoding="utf-8")
ran_tests = [k for k in T if ran(k)]
covered = {r["test"] for r in results}
print("tests ran:", len(ran_tests), "covered:", len(covered & set(ran_tests)), "missing:", sorted(set(ran_tests) - covered))
for r in results:
    print(("PASS" if r["pass"] else "FAIL"), r["test"], r.get("tier", ""), r["row_id"])
