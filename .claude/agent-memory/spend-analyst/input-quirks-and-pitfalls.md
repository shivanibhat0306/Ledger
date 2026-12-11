---
name: input-quirks-and-pitfalls
description: Spend workbook / contracts.csv quirks and pandas pitfalls met while writing clean.py and analyse.py
metadata:
  type: project
---

Input quirks (re-check each run; the inputs win over this note):
- Header row position differs between workbooks (first cell `Service`): some at Excel row 1, some at row 2. With `read_excel(header=None)`, raw index i == Excel row i+1; confirm with openpyxl on the header and one mid-file data row.
- `Date` cells came through as real datetimes (not text); keep the M/D/Y text parser as a fallback anyway.
- contracts.csv `Organisation Name` spells the council several ways (case and with/without "Council"); filter with an anchored case-insensitive regex and log it.
- Some notice end dates are only in `End Date`, some in `Contract end date`: take contract date first, fall back.

Pitfalls and fixes:
- Exclusion order matters: a council can be the payee for pension-fund contributions; the pension pattern runs before inter-authority, and narrative (e.g. "LGPS") must be checked as well as supplier name.
- Do not use "TRUST" or "HEALTH" in the inter-authority pattern: many care providers carry those words.
- Narrative "Other agencies" is not agency staff; match "Agency & Temporary" instead.
- pandas `str.contains` warns on capturing groups: use `(?:...)`.
- When adding descriptive keys to the `matching` dict, do not reuse a class name (near_contain) as a key, or it overwrites the counts.
- The eval greps scripts/ for threshold literals: no threshold figures in limitation text either; derive them from rules.json in an f-string.

**Why:** these cost re-runs in an earlier run.
**How to apply:** read before writing clean.py / analyse.py.
