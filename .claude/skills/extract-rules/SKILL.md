---
name: extract-rules
description: Turns the council's Contract Rules PDF (data/contract-rules.pdf) into outputs/rules.json, every testable rule with a verbatim, page-verified quote and every other clause or table row excluded with a reason. Use when the human runs /extract-rules or asks to extract, re-extract or verify the contract rules.
---

# extract-rules

You turn `data/contract-rules.pdf` into `outputs/rules.json` (shape: `contract/rules.schema.json`;
requirements: SPEC.md §6). Every numbered clause and every appendix table row ends up in exactly
one of `rules` or `excluded`. The proof is
`verify_quotes.py outputs/rules.json data/contract-rules.pdf` printing `ALL CHECKS PASSED`.

You read and judge. You never do arithmetic: thresholds are copied as printed, and every count in
your report comes from a Python one-liner (step 8).

`PY` below means the project's interpreter: `.venv/Scripts/python` on Windows, `.venv/bin/python`
elsewhere. Run every command from the project root. Write scratch text files to `outputs/.cpr/`
(create it). Never write them to `data/`.

## 1. Preconditions: stop if any fails

1. `data/contract-rules.pdf` exists and is non-empty. If not, stop with "the Contract Rules PDF is missing; put it at data/contract-rules.pdf".
2. `PY` exists. If not, stop and say to create the venv (`python -m venv .venv`).
3. `PY scripts/pdftext.py --which` prints a poppler path. If it errors, stop and pass on its
   install message. **Never** call `pdftotext` directly: on Windows the Bash tool finds Git's Xpdf
   build, whose text the verifier does not accept.
4. If `outputs/rules.json` already exists, ask the human before overwriting it. In a
   non-interactive session (`-p`), do not overwrite; stop and say so.

Any failure: stop, say exactly what is missing and how to fix it, and write nothing.

## 2. Get the text: two extractions, two jobs

```
PY scripts/pdftext.py data/contract-rules.pdf outputs/.cpr/plain.txt
PY scripts/pdftext.py data/contract-rules.pdf outputs/.cpr/layout.txt --layout
```

- **Plain text is the only source of quotes.** The verifier normalises this same plain text, so a
  quote copied from it matches. Page N is the Nth form-feed (`\f`) chunk, so count pages with
  Python, never by eye:
  `PY -c "import sys;t=open('outputs/.cpr/plain.txt',encoding='utf-8').read().split('\f');[print(i+1,repr(p[:60])) for i,p in enumerate(t) if p.strip()]"`
- **Layout text decides which words belong to which clause and which table cell.** In the plain
  text, clause numbers and their text drift apart. For example, in §5, plain text puts "5.1.1" and
  "5.2.1" next to the wrong sentences, and the layout shows 5.1 = "councils must publish:", 5.1.1 =
  expenditure over £500, 5.2 = invitations to tender over £5,000, 5.2.1 = the register of contracts.
  Appendix table rows (A, B1, …) are only legible in the layout text. Never quote from it: it adds
  column padding and splits sentences across columns.
- Read the whole document (about 15 pages) once, page by page. It is a rulebook, not a dataset.

Page furniture is never part of a clause or a quote: the footer `$…docx` line and the page number
under it, and lone section numbers (`4`, `5` …) that drift into the plain text between clauses.

## 3. Walk the document: build the inventory before judging

Make an inventory, in document order, of every unit that must be accounted for:

1. **Every dotted clause number** (`1.1`, `4.1.3.2`, `10.7.9.1`, `11.10.3` …). List them with Python,
   not by eye:
   `PY -c "import re;t=open('outputs/.cpr/plain.txt',encoding='utf-8').read();print(re.findall(r'(?m)^\s*(\d+(?:\.\d+)+)\s*$',t))"`
   Include headings with no text of their own (for example 6.23 "Evaluations of Quotes and Tenders").
2. **Every appendix table row.** Label them exactly like this:
   - `App A row 1` … `App A row 4`. Appendix A rows are unlabelled, so number them top to bottom.
   - `App B row A`, `App B row B1`, `App B row B2`, `App B row C`, `App B row D`.
   - `App C row A` … `App C row F`.
3. **Unnumbered text that carries content:** the Appendix B footnotes (`App B note *`, `App B note **`,
   `App B note ***`, `App B note ****`) and the sentence closing Appendix C (`App C closing note`).

Each unit goes into exactly one of `rules` or `excluded`. Parent-and-list structures: see §4 Q4.
Do not use a bare section number (`11`) or a range as a `clause`. Clause labels are matched by
prefix, so `11` would claim every clause in section 11.

## 4. Testable or excluded: four questions, in order

Ask these of every unit. The first question that excludes a unit decides its `reason`.

**Q1. Is there an obligation at all?** Binding wording: *must, shall, no … shall, is required,
shall require, only X may, is a Key Decision*. Exclude, with these reasons:
- `"definition: …"`: 1.4 Threshold, 1.5, 1.6, 1.6.x, 8.1, 8.1.x, App B notes *, **, ****.
- `"purpose: …"` / `"scope: …"` / `"legal basis: …"`: 1.1, 1.2, 1.3, 2.x, 3.1, 3.1.x, 3.6.
- `"describes options, no obligation"`: 6.3, 6.12.
- `"discretionary (should/may), no named approver gates it"`: *should* or *may* alone. Examples:
  6.8, 6.9, 6.17, 10.1, 11.2 ("should consider requiring a performance bond"), 11.7. **Exception:**
  keep discretion that a named approver gates. 6.26 ("Save in exceptional circumstances approved
  in advance by the relevant Service Director all contracts shall…") is a rule.

**Q2. Is the obligation concrete?** It names an action, a record or a decision someone could look for.
Exclude:
- `"principle with no concrete action"`: 3.4, 6.7, 6.13, 6.18, 10.7.10.
- `"delegates to a document not in the PDF"`: only when the clause's whole content is "comply with
  / follow / meet <a document not in the PDF>", with no act of its own. Examples: 6.1 and 6.1.x
  (statutes, Constitution, intranet guidance), 6.2 (precedence), 6.5 (thresholds published on the
  intranet), 6.6 (transitional advice), 7.6 (waiver conditions in the legislation).
- **General rule: an outside standard does not exclude a concrete act.** A *shall/must* attached
  to a concrete act stays a rule even when the standard for that act lives outside the PDF. The
  auditor can still check that the act happened. Example: 6.25 ("Tenders subject to the provisions
  of the Procurement Legislation shall be evaluated in accordance with the legislative provisions")
  is a `required-action` rule, quoting its first sentence.

**Q3. Could an auditor answer yes or no for one contract or payment from the council's records?**
This is the SPEC test. Keep the rule if a sample contract or payment plus the council's files
settles it. Exclude `"not testable against a contract or payment: …"` for obligations about the
Seal itself, legal proceedings or counsel: 11.6 (custody of the Seal), 11.7 (may be affixed),
11.8 (attestation; its record is the 11.9 register entry), 11.10 and 11.10.x (non-contract
documents to seal), 11.12 (legal proceedings), 11.14 (Counsel).

**General rule: a duty to keep a register or record is testable.** A *shall/must* to keep a
register, a numbered record or a retained copy can be checked by asking for it. Keep it as a
`required-action` rule, even inside a section otherwise about custody, signing authority or
permissions. Quote the sentence that carries the duty. Examples:
- 11.9: a numbered sealing-register entry for every sealing.
- 11.13: "A register of such documents shall be kept by the Monitoring Officer…". Quote that
  sentence, not the deemed-authority sentence before it.
- Also keep 11.11 (contracts above Threshold shall be sealed).

**Q4. Is it already captured?**
- **Duplicates:** `"duplicate of CPR-NN"`. Keep the more specific one. Only a pure pointer is a
  duplicate: 7.1 and 7.7 just say the exclusions are in Appendix C, so the App C rows are the rules.
  3.3 restates that the Rules apply to schools.
- **General rule: a cross-reference that adds its own condition is a rule.** If a clause points to
  an appendix or another clause *and* adds something of its own (a timing such as "before", a
  trigger, a record), keep it as its own rule. Example: 4.4 ("approval in accordance with Appendix
  A is required before the contract can be awarded") adds *prior* approval to Appendix A. It is an
  `approver` rule with approver "approval in accordance with Appendix A".
- **Parent with list items that only finish one sentence** (4.1 → 4.1.1–4.1.3.3; 10.7.9 →
  10.7.9.1–10.7.9.2): one rule at the parent, quoting the parent's own sentence. Each item is
  excluded as `"list item of 4.1, captured in CPR-NN"`.
- **Parent whose items are each a separate act** (7.4.x, 7.5.x, 10.7.1–10.7.8, 11.4.x, 11.5.x):
  each item is its own rule, quoting the item. The parent is excluded as `"introduces list items
  7.5.1–7.5.4, each a rule"`, unless the parent sentence itself carries a testable act of its own.
- **Genuinely unclear:** `"ambiguous: <what is unclear>"`. Never guess a meaning to make it testable.

**Keep** everything else with a concrete, checkable obligation. These are decided for this
document; apply them:
- **Transparency (keep):** 5.1.1 (publish expenditure over £500: `spend-data`) and 5.2
  (publish invitations to tender over £5,000: `contracts-register`). 5.2.1 (a register of contracts:
  `contracts-register`) and 5.3 (monthly reporting to the board: `council-records`) are judged on
  the same four questions.
- **Clauses mixing *should* and *must*** (for example 9.3: "should document…" then "Such
  documentation must be kept for three years"): keep the clause and quote only the *must* sentence.
- **Appendix B:** exactly one rule per row (A, B1, B2, C, D). Quote the Award Procedure cell. Put
  the Advertising cell's requirement in `condition` (for example "…; advertising: a contract notice
  must be published on the CDP"). Do not make a second rule for it.
- **Appendix A:** one `approver` rule per row (4 rows).
- **Appendix C:** a row is a rule when its "Written record and approval" cell carries an obligation
  (approval required, record kept). Quote that cell. Use the layout text to pair each circumstance
  with its approval cell: the long two-band approval cell belongs to **row E** (variation), and
  "Approval of the S151 Officer" belongs to **row D** (extension). The row C circumstance is garbled
  ("…being undertaken a competition has already been…"): the approval cell is still clear, so keep
  the row and record the garbling in `notes`.
- **Ruled exclusions (the auditor decided these; do not reopen them):**
  - 6.11: `"ambiguous: 'potential cross border interest' is not defined and the clause refers to
    tenderers from other member states"`.
  - 8.3: `"no obligation: grants an exemption where a Purchasing Scheme is used; its advice
    sentence is discretionary (should)"`.
- **App C closing note** ("where an exemption is applied all contracts … more than the Threshold must
  be approved by the relevant board"): keep it as an `approver` rule.

## 5. Fields of a rule

| Field | How |
|---|---|
| `rule_id` | `CPR-01`, `CPR-02`, … zero-padded, sequential in **document order** (the order of `clause` in the PDF). Renumber everything if you insert one. |
| `clause` | As printed (`6.16`, `7.4.2`) or a label from §3 (`App B row B1`). |
| `page` | The form-feed page on which the quote sits. |
| `type` | First match wins: **anti-avoidance** (prohibits splitting or structuring: 6.16) → **approver** (the test is *who* approved or decided: App A rows, App C rows, 4.3, 4.4, 7.3, 7.4.x, 7.5.3, 11.1, 11.4.2) → **threshold** (a money band decides *which process* applies: App B rows, 6.19, 11.11, 5.1.1, 5.2) → **required-action** (everything else). |
| `scope` | `goods-services`, `works-concession-light-touch` (as App B row B2/C name them), or `all`. Use `all` unless the text restricts the rule to one contract type. |
| `condition` | When the rule applies, in the document's words ("contract value above the relevant Threshold and less than £500,000"). |
| `threshold_low` / `threshold_high` | GBP integers **as printed**. Never computed, never from memory. `null` when open-ended or given by a named figure. |
| `*_inclusive` | `true` if the printed bound includes the value, `false` if not, `null` if there is no bound. "£25,000 or more" → low 25000, inclusive. "Above £1,000" / "over £500,000" / "exceeds £5,000" → low as printed, not inclusive. "less than £25,000" → high 25000, not inclusive. "up to" → inclusive. "more than £24,999.99" → low 25000, inclusive (SPEC §6.5). "£2.5million" → 2500000. |
| `threshold_low_ref` / `threshold_high_ref` | When a bound is a named external figure ("the Threshold", "the relevant Threshold"): leave the number `null` and set the ref to a key in `parameters`. Contract-type-specific → that type's key. "relevant" or "appropriate" with scope `all` → `threshold_relevant`. |
| `required_action` | One imperative sentence using the **document's own verbs and nouns** ("Seek at least one quote from an appropriate source.", "Seal the contract.", "Advertise on the CDP before any other medium."). `null` only for a pure approver rule with no act. |
| `approver` | The officer or body the clause names as **approving, deciding or responsible for the act** (who must keep the register, produce the report, notify, open the tenders). Use the title **exactly as printed** ("S.151 Officer", "Monitoring Officer", "relevant board", "Executive", "relevant Service Director", "Legal Services"; join several with " and "). `null` only when the clause names no one, or only a generic "officers". |
| `evidence_source` | The most public source that could test it. `spend-data`: payments, splitting, £500 publication. `contracts-register`: notices, adverts, ITTs, awards, the contract register. `council-records`: approvals, reports, files, seals. |
| `verbatim_quote` | §6. |

**`parameters`** (all `value: null`; only the auditor supplies a value, with a source). Use these keys:
- `threshold_goods_services`
- `threshold_works_concession`
- `threshold_light_touch`
- `threshold_relevant`, with description "whichever of the three applies to the contract's type",
  `defined_by: "1.4; App B note ***"`

Each parameter has a `description` and `defined_by` (the clauses that name it). Never fill a
statutory value from memory or the web.

**`notes`**: document-level observations, each citing clauses. Record them, do not resolve them.
Examples to look for:
- blanks ("Parts [] (CallIn)" in App A row 3; "Part []" on page 1)
- bands that leave a value uncovered (exactly £500,000 between App A rows 2 and 3, and between
  App B rows B2 and C; 4.3 "over £500,000")
- 7.2's £24,999.99 against App B's £25,000
- App C row E's approval cell speaking of an "extension report"
- the garbled App C row C
- clause numbers in the plain text that drift from their text (§5)

**`source`**:
- `file`: `data/contract-rules.pdf`
- `title`: the title as printed
- `version`: `null` unless printed
- `pages`: the count from the page one-liner
- `extracted_on`: today's ISO date
- `extraction_tool`: `"scripts/pdftext.py (poppler pdftotext)"`

## 6. Copying a verbatim quote

- Copy the **complete sentence(s)** from `plain.txt`. Take at least one sentence and at most the
  clause. Table rows: the obligation cell, as one unit.
- Join line breaks with one space. Change nothing else: keep curly quotes (’ “ ”), £, asterisks
  (`SME*`, `****(where`), dashes, odd spacing inside words and typos ("such decision have been
  made"). Do not fix grammar, expand abbreviations, or add or remove words.
- Leave out the clause number, list bullets and page furniture (§2). A quote never crosses a page
  footer: if a clause straddles pages, quote the sentence that lies wholly on one page and set
  `page` to that page.
- The verifier finds the quote anywhere on the page, so a quote shared by two rows passes. Still
  copy each row's own cell (for example B1 has `****(where`, B2 has `**** (where`).

## 7. Write, verify, fix: loop until clean

1. Write `outputs/rules.json`, UTF-8, with keys `source, parameters, notes, rules, excluded`.
2. Run `PY .claude/skills/extract-rules/verify_quotes.py outputs/rules.json data/contract-rules.pdf`.
3. For each `FAIL`:
   - **quote NOT FOUND**: re-open `plain.txt` at that clause and re-copy the sentence character for
     character. The usual causes are a paraphrased word, a lost asterisk, a straight quote typed for
     a curly one, or a stray page number included.
   - **page mismatch**: set `page` to the page the verifier names.
   - **straddles a page boundary**: shorten the quote to one page.
   - **ids not sequential**: renumber in document order.
   - **ref not declared**: add the key to `parameters` with `value: null`.
4. Re-run until it prints `ALL CHECKS PASSED`. **Never loosen a quote to pass:** do not trim it to
   a fragment, swap in other words or drop the hard part. If it cannot be found, it is wrong; copy it
   again. Never edit `verify_quotes.py`.
5. **Coverage check.** Every dotted clause from §3 must appear exactly once across `rules` and
   `excluded`, and so must every App row:
   `PY -c "import re,json;t=open('outputs/.cpr/plain.txt',encoding='utf-8').read();d=json.load(open('outputs/rules.json',encoding='utf-8'));inv=set(re.findall(r'(?m)^\s*(\d+(?:\.\d+)+)\s*$',t));got=[x['clause'] for x in d['rules']+d['excluded']];print('missing',sorted(inv-set(got)));print('twice',sorted({c for c in got if got.count(c)>1}));print('app',sorted(c for c in got if c.startswith('App')))"`
   Fix anything missing or doubled, then re-run the verifier.

## 8. Report to the human

Get every number with Python, for example:
`PY -c "import json,collections as c;d=json.load(open('outputs/rules.json',encoding='utf-8'));print(c.Counter(r['type'] for r in d['rules']),len(d['rules']),len(d['excluded']),list(d['parameters']))"`

Then give:
1. The verifier's final line, verbatim.
2. Rule counts by type, the excluded count, and the parameters awaiting the auditor (all `null`).
3. A compact table: `rule_id | clause | type | low–high (or ref) | approver`.
4. The `notes`.
5. **Three quotes to spot-check** against the PDF: one appendix row, one clause with a £ bound and
   one approver rule, each with its page.
6. Any `ambiguous:` exclusions, for the human to rule on.

Last, delete the scratch folder `outputs/.cpr/` so `outputs/` holds only `rules.json`'s siblings.

## 9. Not this skill's job

- Rating risk, analysing spend or contracts data, or deciding whether the council complied.
- Filling statutory thresholds or any `parameters` value.
- Editing `data/`, `contract/` or the verifier, or writing any other file in `outputs/`.
- Calling anything a breach. These are rules to test, not findings.
