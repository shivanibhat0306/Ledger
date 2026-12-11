"""Clean the spend workbooks and contracts.csv into outputs/analytics-full/.

Writes spend-clean.csv, spend-excluded.csv, notices-clean.csv, cleaning-log.json.
Stops (writes nothing) on missing or malformed input.
"""
import json, re, sys
from datetime import datetime, date
from pathlib import Path

import openpyxl
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SPEND_DIR = ROOT / "data" / "spend"
CONTRACTS = ROOT / "data" / "contracts.csv"
OUT = ROOT / "outputs" / "analytics-full"
SHEET = "Data to publish"
EXPORT_CAP_ROWS = 10 ** 3   # Contracts Finder export row cap (a data fact, not a threshold)
COLS = ["Service", "Expenditure category", "Narrative", "Date", "Net amount", "Supplier name"]

# ---- supplier normalisation: ONE function, used on spend and notices -------------------
DROP_WORDS = {"LTD", "LIMITED", "PLC", "LLP", "LLC", "INC", "CIC", "CIO", "UK", "THE"}


def supplier_norm(name):
    s = str(name).upper()
    s = re.sub(r"[’'`]", "", s)
    s = s.replace("&", " AND ")
    s = re.sub(r"\([^)]*\)?|\[[^\]]*\]?", " ", s)      # bracketed qualifiers
    s = re.sub(r"\bT\s*/\s*A\b.*$", " ", s)              # trading-as tails
    s = re.sub(r"[^A-Z0-9 ]", " ", s)
    toks = [t for t in s.split() if t not in DROP_WORDS]
    return " ".join(toks)


# ---- exclusions ------------------------------------------------------------------------
REDACTED_RE = r"^\s*redacted\s*$"
PENSION_RE = r"LGPS|PENSION|SUPERANNUATION"
INTER_AUTHORITY_RE = (r"\bCOUNCIL\b|\bNHS\b|ROYAL BOROUGH|\bICB\b|INTEGRATED CARE BOARD|CLINICAL COMMISSIONING"
                      r"|\bPOLICE\b|FIRE (?:AND|&) RESCUE|\bHMRC\b|HM REVENUE|DEPARTMENT FOR|MINISTRY OF"
                      r"|ENVIRONMENT AGENCY|COMBINED AUTHORITY")

# ---- tags: first match wins, built from inspected Expenditure category / Narrative values -
CARE_SERVICES_RE = r"Social Care|SEND|Education"
CARE_TPP_NARRATIVES_RE = r"^(?:Private Contractors|Private Contractors Additional Cost|Voluntary Associations|Other agencies|Payment to contractor)$"
TAG_RULES = [
    ("care_or_education_placement", {
        "narrative": r"Allowances for provision care|Adult Placement|Payments to Carers|placement|residential|nursing|foster",
        "or": "Expenditure category == 'Third Party Payments' AND Service ~ /" + CARE_SERVICES_RE +
              "/ AND Narrative ~ /" + CARE_TPP_NARRATIVES_RE + "/"}),
    ("grant", {"narrative": r"Grant|Direct Payment|Rent Rebates", "category": r"^Transfer Payment$"}),
    ("agency_staff", {"narrative": r"Agency & Temporary|Temporary Staff|Locum|Interim"}),
    ("premises_non_procurement", {"narrative": r"^Rents$|Rates|Premises Insurance|Service Charge"}),
    ("general_procurement", {"else": True}),
]


def tag_rows(df):
    nar = df["Narrative"].fillna("").astype(str)
    cat = df["Expenditure category"].fillna("").astype(str)
    svc = df["Service"].fillna("").astype(str)
    tag = pd.Series("", index=df.index)
    masks = {
        "care_or_education_placement":
            nar.str.contains(TAG_RULES[0][1]["narrative"], case=False, regex=True)
            | ((cat == "Third Party Payments") & svc.str.contains(CARE_SERVICES_RE, regex=True)
               & nar.str.contains(CARE_TPP_NARRATIVES_RE, regex=True)),
        "grant": nar.str.contains(TAG_RULES[1][1]["narrative"], case=False, regex=True)
                 | cat.str.contains(TAG_RULES[1][1]["category"], regex=True),
        "agency_staff": nar.str.contains(TAG_RULES[2][1]["narrative"], case=False, regex=True),
        "premises_non_procurement": nar.str.contains(TAG_RULES[3][1]["narrative"], case=False, regex=True),
    }
    for name, m in masks.items():
        tag[(tag == "") & m] = name
    tag[tag == ""] = "general_procurement"
    return tag


def stop(msg):
    print("STOP:", msg)
    sys.exit(2)


def parse_pay_date(v, rid):
    if isinstance(v, (datetime, pd.Timestamp)):
        return v.date()
    if isinstance(v, date):
        return v
    if isinstance(v, str):
        for fmt in ("%m/%d/%Y %H:%M:%S", "%m/%d/%Y %H:%M", "%m/%d/%Y"):   # text dates are M/D/Y
            try:
                return datetime.strptime(v.strip(), fmt).date()
            except ValueError:
                pass
    stop(f"unparseable Date {v!r} at {rid}")


def load_workbook(path):
    xl = pd.ExcelFile(path)
    if SHEET not in xl.sheet_names:
        stop(f"{path.name} lacks the '{SHEET}' sheet")
    raw = pd.read_excel(path, sheet_name=SHEET, header=None)
    hits = raw.index[raw[0].astype(str).str.strip() == "Service"]
    if len(hits) == 0:
        stop(f"{path.name}: no row whose first cell is 'Service'")
    h = int(hits[0])
    header = [str(c).strip() if pd.notna(c) else "" for c in raw.iloc[h].tolist()]
    header = header[:len(COLS)] if all(x == "" for x in header[len(COLS):]) else header
    if header != COLS:
        stop(f"{path.name}: columns {header} are not exactly {COLS}")
    d = raw.iloc[h + 1:, :len(COLS)].copy()
    d.columns = COLS
    d["sheet_row"] = d.index + 1                      # raw index 0 == Excel row 1
    blank = d[COLS].isna().all(axis=1)
    d = d[~blank]
    # check header row and one data row against openpyxl
    ws = openpyxl.load_workbook(path, read_only=True)[SHEET]
    hdr_xl = next(i for i, r in enumerate(ws.iter_rows(values_only=True), 1) if r and r[0] == "Service")
    if hdr_xl != h + 1:
        stop(f"{path.name}: header row mismatch pandas {h + 1} vs openpyxl {hdr_xl}")
    probe = d.iloc[len(d) // 2]
    xl_row = next(ws.iter_rows(min_row=int(probe["sheet_row"]), max_row=int(probe["sheet_row"]), values_only=True))
    if str(xl_row[5]) != str(probe["Supplier name"]) or float(xl_row[4]) != float(probe["Net amount"]):
        stop(f"{path.name}: sheet_row check failed at row {probe['sheet_row']}")
    d["source_file"] = path.name
    d["row_id"] = d["source_file"] + ":" + d["sheet_row"].astype(str)
    return d, h + 1, int(blank.sum()), int(probe["sheet_row"])


def main():
    files = sorted(SPEND_DIR.glob("*.xlsx"))
    if not files:
        stop("no workbooks in data/spend/")
    log = {"generated_at": datetime.now().isoformat(timespec="seconds"), "script": "scripts/clean.py",
           "workbooks": {}, "exclusions": {}, "tags": {}, "notices": {}, "warnings": []}
    parts = []
    for f in files:
        d, hdr, blanks, probe = load_workbook(f)
        nulls = d[["Date", "Net amount", "Supplier name"]].isna().any(axis=1)
        if nulls.any():
            stop(f"{f.name}: {int(nulls.sum())} rows with null Date/Net amount/Supplier name, e.g. "
                 + ", ".join(d.loc[nulls, "row_id"].head(5)))
        try:
            d["Net amount"] = pd.to_numeric(d["Net amount"], errors="raise").astype(float)
        except Exception as e:
            stop(f"{f.name}: non-numeric Net amount ({e})")
        d["pay_date"] = [parse_pay_date(v, r) for v, r in zip(d["Date"], d["row_id"])]
        d["Date"] = d["Date"].astype(str)
        log["workbooks"][f.name] = {
            "header_row": hdr, "rows": len(d), "gbp": round(float(d["Net amount"].sum()), 2),
            "date_min": str(min(d["pay_date"])), "date_max": str(max(d["pay_date"])),
            "blank_rows_dropped": blanks, "sheet_row_checked_against_openpyxl": probe}
        parts.append(d)
    df = pd.concat(parts, ignore_index=True)
    df["pay_date"] = pd.to_datetime(df["pay_date"]).dt.strftime("%Y-%m-%d")
    df["supplier_norm"] = df["Supplier name"].map(supplier_norm)
    empty_norm = df["supplier_norm"] == ""
    if empty_norm.any():
        log["warnings"].append(f"{int(empty_norm.sum())} supplier names normalised to empty; upper-cased name used")
        df.loc[empty_norm, "supplier_norm"] = df.loc[empty_norm, "Supplier name"].astype(str).str.upper().str.strip()
    df["tag"] = tag_rows(df)

    sup = df["Supplier name"].astype(str)
    nar = df["Narrative"].fillna("").astype(str)
    reason = pd.Series("", index=df.index)
    reason[sup.str.contains(REDACTED_RE, case=False, regex=True)] = "redacted"
    reason[(reason == "") & (sup.str.contains(PENSION_RE, case=False, regex=True)
                             | nar.str.contains(PENSION_RE, case=False, regex=True))] = "pension_statutory"
    ia = (reason == "") & sup.str.contains(INTER_AUTHORITY_RE, case=False, regex=True)
    reason[ia] = "inter_authority"
    reasons_text = {
        "redacted": "Supplier published as 'Redacted' (many payees); never used in a supplier-level test.",
        "pension_statutory": f"Pension / statutory payments matched by /{PENSION_RE}/ on supplier name or narrative.",
        "inter_authority": "Payments to other public authorities (councils, NHS and similar) matched on supplier name.",
    }
    for k, txt in reasons_text.items():
        m = reason == k
        log["exclusions"][k] = {"rows": int(m.sum()), "gbp": round(float(df.loc[m, "Net amount"].sum()), 2), "reason": txt}
    log["exclusions"]["inter_authority"]["pattern"] = INTER_AUTHORITY_RE
    log["exclusions"]["inter_authority"]["top20_names"] = {
        str(k): int(v) for k, v in sup[ia].value_counts().head(20).items()}
    log["exclusions"]["pension_statutory"]["pattern"] = PENSION_RE

    excl = df[reason != ""].copy()
    excl["reason"] = reason[reason != ""]
    clean = df[reason == ""].copy()

    log["tags"] = {"order_first_match_wins": [t[0] for t in TAG_RULES], "keyword_rules": {t[0]: t[1] for t in TAG_RULES},
                   "counts": {t: {"rows": int((clean["tag"] == t).sum()),
                                  "gbp": round(float(clean.loc[clean["tag"] == t, "Net amount"].sum()), 2)}
                              for t in [x[0] for x in TAG_RULES]}}
    neg = df["Net amount"] < 0
    log["credits"] = {"rows": int(neg.sum()), "gbp": round(float(df.loc[neg, "Net amount"].sum()), 2),
                      "note": "Credits stay in the population; tests use Net amount > 0."}
    if neg.any():
        log["warnings"].append(f"{int(neg.sum())} negative amounts (credits) kept in population")

    col_order = ["row_id", "source_file", "sheet_row", "pay_date", "Service", "Expenditure category", "Narrative",
                 "Date", "Net amount", "Supplier name", "supplier_norm", "tag"]
    window_start = min(df["pay_date"])

    # ---- contracts.csv ---------------------------------------------------------------
    notices = None
    if CONTRACTS.exists():
        c = pd.read_csv(CONTRACTS, dtype=str, keep_default_na=False)
        sup_col = "Supplier [Name|Address|Ref type|Ref Number|Is SME|Is VCSE]"
        need = ["Notice Identifier", "Organisation Name", "Awarded Value", sup_col, "Start Date", "End Date",
                "Contract start date", "Contract end date", "Published Date", "Title"]
        missing = [x for x in need if x not in c.columns]
        if missing:
            stop(f"contracts.csv lacks columns {missing}")
        org_re = r"^\s*west berkshire(?: council)?\s*$"
        keep = c["Organisation Name"].str.contains(org_re, case=False, regex=True)
        cc = c[keep].copy()

        def dmy(s):
            s = (s or "").strip()
            if not s:
                return None
            try:
                return datetime.strptime(s[:10], "%d/%m/%Y").date().isoformat()   # D/M/Y
            except ValueError:
                stop(f"contracts.csv: unparseable D/M/Y date {s!r}")

        rows = []
        for _, r in cc.iterrows():
            blocks = re.findall(r"\[([^\]]*)\]", r[sup_col])
            start = dmy(r["Contract start date"]) or dmy(r["Start Date"])
            end = dmy(r["Contract end date"]) or dmy(r["End Date"])
            try:
                award = float(r["Awarded Value"]) if r["Awarded Value"].strip() else None
            except ValueError:
                stop(f"contracts.csv: non-numeric Awarded Value {r['Awarded Value']!r}")
            for b in blocks or [""]:
                el = b.split("|")
                name = el[0].strip() if el else ""
                rows.append({
                    "notice_id": r["Notice Identifier"], "title": r["Title"], "supplier_name": name,
                    "supplier_norm": supplier_norm(name) if name else "",
                    "companies_house": el[3].strip() if len(el) > 3 and el[2].strip() == "COMPANIES_HOUSE" else "",
                    "n_suppliers_on_notice": len(blocks), "awarded_value": award,
                    "start_date": start, "end_date": end, "published": r["Published Date"][:10],
                    "active_in_window": (end is None) or (end >= window_start)})
        notices = pd.DataFrame(rows)
        warns = []
        if len(c) == EXPORT_CAP_ROWS:
            warns.append(f"contracts.csv has exactly {EXPORT_CAP_ROWS:,} rows: the export may be capped.")
        years = cc["Published Date"].str[:4].value_counts().sort_index()
        if len(years) > 2:
            med = years.median()
            thin = [y for y, n in years.items() if n < med / 2 and y not in (years.index.min(), years.index.max())]
            if thin:
                warns.append(f"Published years look thin relative to the median: {thin}; the export may be incomplete.")
        log["notices"] = {
            "rows_read": len(c), "organisation_filter": org_re, "kept_for_council": int(keep.sum()),
            "other_buyers_dropped": int((~keep).sum()), "notice_supplier_rows": len(notices),
            "active_in_window_notices": int(notices.loc[notices["active_in_window"], "notice_id"].nunique()),
            "window_start": window_start, "published_by_year": {str(k): int(v) for k, v in years.items()},
            "award_value_zero_notices": int(notices.loc[notices["awarded_value"] == 0, "notice_id"].nunique()),
            "warnings": warns,
            "caveat": "Contracts Finder carries only awards above its publication threshold. A missing contract notice is a prompt to check the council's register, never evidence of off-contract spend."}
        log["warnings"] += warns
    else:
        log["notices"] = {"contracts_present": False}

    OUT.mkdir(parents=True, exist_ok=True)
    clean[col_order].to_csv(OUT / "spend-clean.csv", index=False)
    excl[col_order + ["reason"]].to_csv(OUT / "spend-excluded.csv", index=False)
    if notices is not None:
        notices.to_csv(OUT / "notices-clean.csv", index=False)
    log["rows_raw"] = len(df)
    log["rows_clean"] = len(clean)
    (OUT / "cleaning-log.json").write_text(json.dumps(log, indent=2, default=str), encoding="utf-8")
    print(f"rows_raw={len(df)} clean={len(clean)} excluded={len(excl)}")
    print("exclusions:", {k: (v["rows"], v["gbp"]) for k, v in log["exclusions"].items()})
    print("tags:", {k: v["rows"] for k, v in log["tags"]["counts"].items()})
    print("headers:", {k: v["header_row"] for k, v in log["workbooks"].items()})
    print("notices:", {k: v for k, v in log["notices"].items() if k not in ("caveat", "published_by_year")})
    print("warnings:", log["warnings"])


if __name__ == "__main__":
    main()
