"""Scratch builder for outputs/history.json (findings-analyst). Quotes are sliced from the
plain text produced by scripts/pdftext.py, whitespace collapsed only, so they are verbatim."""
import json, re, sys, datetime
from pathlib import Path

ROOT = Path(sys.argv[1])
C = ROOT / "outputs" / ".committee"
ANN, Q3 = "audit-completed-work-2024-25-annual.pdf", "audit-completed-work-2025-26-q3.pdf"
PLAN, STRAT = "internal-audit-plan-2025-28.pdf", "risk-management-strategy-2024-27.pdf"
R = "£"

_pages = {}
def page(f, n):
    if f not in _pages:
        t = (C / (f[:-4] + ".plain.txt")).read_text(encoding="utf-8").split("\f")
        if t and not t[-1].strip():
            t.pop()
        _pages[f] = [re.sub(r"\s+", " ", p).strip() for p in t]
    return _pages[f][n - 1]

def npages(f):
    page(f, 1)
    return len(_pages[f])

def q(f, n, start, end=None):
    p = page(f, n)
    i = p.find(start)
    if i < 0:
        raise SystemExit(f"start anchor not found {f} p{n}: {start!r}")
    if end is None:
        return p[i:i + len(start)]
    j = p.find(end, i)
    if j < 0:
        raise SystemExit(f"end anchor not found {f} p{n}: {end!r}")
    return p[i:j + len(end)]

def S(f, n, start, end=None, **kw):
    return {**kw, "source": f, "pdf_page": n, "quote": q(f, n, start, end)}

# ---------------- audits
A = []
def aud(f, n, start, end, title, opinion, impl, rel, why, **kw):
    A.append(S(f, n, start, end, id=f"AUD-{len(A)+1:02d}", audit_title=title, opinion=opinion,
               implementation_opinion=impl, procurement_relevance=rel, relevance_reason=why, **kw))

ann_c = dict(report="Internal Audit Plan Update Report (End of March 2025)", section="1) COMPLETED AUDITS")
ann_f = dict(report="Internal Audit Plan Update Report (End of March 2025)", section="2) COMPLETED FOLLOW UPS")
ann_o = dict(report="Internal Audit Plan Update Report (End of March 2025)", section="3) COMPLETED ADVISORY REVIEWS/OTHER WORK")
q3_c = dict(report="Internal Audit Plan Update Report (End of December 2025)", section="1) COMPLETED AUDITS")
NOSCOPE = "the papers give the title only, no scope"

aud(ANN, 1, "Contract Letting Reasonable Assurance", None, "Contract Letting", "Reasonable Assurance", None, "direct",
    "title names the letting of contracts, i.e. procurement and contract award", directorate="Finance, Property and Procurement", **ann_c)
aud(ANN, 1, "Housing Benefit and Council Tax Hardship Fund Reasonable Assurance", None, "Housing Benefit and Council Tax Hardship Fund",
    "Reasonable Assurance", None, "none", f"title names housing benefit and a council tax hardship fund, not purchasing or supplier payments; {NOSCOPE}",
    directorate="Finance, Property and Procurement", **ann_c)
aud(ANN, 1, "Bank Reconciliation Substantial Assurance", None, "Bank Reconciliation", "Substantial Assurance", None, "indirect",
    f"title names reconciliation of bank records, a financial control that covers payments generally; {NOSCOPE}",
    directorate="Finance, Property and Procurement", **ann_c)
aud(ANN, 1, "Systems Security (Firewall,", "Traffic Management) Reasonable Assurance", "Systems Security (Firewall, Antivirus, Traffic Management)",
    "Reasonable Assurance", None, "none", "title names IT security controls, not purchasing or payments", directorate="Transformation", **ann_c)
aud(ANN, 1, "Joint Agreement Governance Advisory", "no opinion given", "Joint Agreement Governance", "Advisory - no opinion given", None,
    "indirect", f"title names governance of a joint agreement, a partnership arrangement; {NOSCOPE}", directorate="Public Health", **ann_c)
aud(ANN, 1, "Public Protection Partnership", "Financial Control Processes Substantial Assurance",
    "Public Protection Partnership – Financial Control Processes", "Substantial Assurance", None, "indirect",
    f"title names financial control processes of a partnership; {NOSCOPE}", directorate="Communities", **ann_c)
aud(ANN, 1, "Springfield Substantial Assurance", None, "Springfield", "Substantial Assurance", None, "none",
    f"school audit listed under Schools / Primary; {NOSCOPE}", directorate="Schools / Primary", **ann_c)
aud(ANN, 1, "St Paul", "Reasonable Assurance", "St Paul’s", "Reasonable Assurance", None, "none",
    f"school audit listed under Schools / Primary; {NOSCOPE}", directorate="Schools / Primary", **ann_c)
aud(ANN, 1, "St John and St Nicolas Federation Reasonable Assurance", None, "St John and St Nicolas Federation", "Reasonable Assurance",
    None, "none", f"school audit listed under Schools / Primary; {NOSCOPE}", directorate="Schools / Primary", **ann_c)
aud(ANN, 1, "Fixed Asset Register", None, "Fixed Asset Register", "Advisory – no opinion", "Satisfactory", "none",
    f"title names the register of fixed assets, not purchasing or payments; {NOSCOPE}",
    directorate="Resources/Finance, Property and Procurement", **ann_f)
aud(ANN, 2, "Garland (now Burghfield Common Federation) Weak Unsatisfactory", None, "Garland (now Burghfield Common Federation)",
    "Weak", "Unsatisfactory", "none", f"school follow up listed under Schools / Primary; {NOSCOPE}", directorate="Schools / Primary", **ann_f)
aud(ANN, 2, "Westwood Farm", None, "Westwood Farm", "Limited Assurance", "Satisfactory", "none",
    f"school follow up listed under Schools / Primary; {NOSCOPE}", directorate="Schools / Primary",
    note="plain text separates this row's opinion cells from the title; the opinion pairing is read from the layout text", **ann_f)
aud(ANN, 2, "Transformation SWOT", None, "Transformation SWOT", None, None, "none",
    "title names a review of transformation, not purchasing or payments; listed as advisory review/other work with no opinion column",
    directorate="Transformation, Customer and ICT", **ann_o)
aud(Q3, 1, "Recruitment (Talent Attraction) and Retention", None, "Recruitment (Talent Attraction) and Retention", "Reasonable Assurance",
    None, "none", "title names recruitment and retention of staff, not purchasing or payments", directorate="Strategy and Governance",
    note="plain text separates this row's opinion cell from the title; the opinion pairing is read from the layout text", **q3_c)
aud(Q3, 1, "Accounts Payable Reasonable Assurance", None, "Accounts Payable", "Reasonable Assurance", None, "direct",
    "title names accounts payable, i.e. payments to creditors and suppliers", directorate="Finance, Property and Procurement", **q3_c)
aud(Q3, 1, "Personal Budgets (Direct Payments) Limited Assurance", None, "Personal Budgets (Direct Payments)", "Limited Assurance", None,
    "indirect", f"title names direct payments made under personal budgets, payments rather than council purchasing; {NOSCOPE}",
    directorate="Children with Disabilities and SEN Teams", **q3_c)
aud(Q3, 1, "Separated Children (UASC) Substantial Assurance", None, "Separated Children (UASC)", "Substantial Assurance", None, "none",
    f"title names a children's service area, not purchasing or payments; {NOSCOPE}", directorate="Children and Family", **q3_c)
aud(Q3, 1, "Purchase of Residential and Nursing Care Provision Reasonable Assurance", None,
    "Purchase of Residential and Nursing Care Provision", "Reasonable Assurance", None, "direct",
    "title names the purchase of residential and nursing care, i.e. commissioning of care placements", directorate="Adult Social Care", **q3_c)
aud(Q3, 1, "Winchcombe Reasonable Assurance", None, "Winchcombe", "Reasonable Assurance", None, "none",
    f"school audit listed under Schools / Primary; {NOSCOPE}", directorate="Schools / Primary", **q3_c)
aud(Q3, 1, "Curridge Substantial Assurance", None, "Curridge", "Substantial Assurance", None, "none",
    f"school audit listed under Schools / Primary; {NOSCOPE}", directorate="Schools / Primary", **q3_c)

# ---------------- opinion basis
opinion_basis = {
    "overall_opinion_note": [
        S(ANN, 1, "The overall opinion is derived from", "size/complexity of the system being reviewed)."),
        S(Q3, 1, "The overall opinion is derived from", "size/complexity of the system being reviewed)."),
    ],
    "assurance_level_definitions": None,
    "assurance_level_definitions_note": "The papers print the levels (e.g. Substantial, Reasonable, Limited Assurance, Weak; implementation "
                                        "Satisfactory / Unsatisfactory) but do not define them. See gap assurance-level-definitions.",
    "annual_opinion_basis": [
        S(PLAN, 5, "An annual assurance report and interim update reports", "on the outcomes of Internal Audit work."),
        S(PLAN, 3, "The key purpose of this report is to set out a risk-based plan", "Annual Governance Statement."),
        S(STRAT, 27, "The aim of internal audit", "identified, assessed and managed to a defined acceptable level."),
    ],
    "annual_opinion_basis_note": "The papers state the purpose of the annual assurance report but not how the annual opinion is formed. "
                                 "See gap annual-opinion-basis.",
}

# ---------------- audit approach
audit_approach = {
    "statements": [
        S(PLAN, 3, "The proposed work programme for Internal Audit for the period 2025-2028", "over a three-year timeframe.", topic="risk-based method"),
        S(PLAN, 4, "The document also sets out how the audit risk assessment/scheduling of audits is carried out.", topic="risk assessment method location"),
        S(PLAN, 5, "As set out in the Reporting Protocol we treat the relevant Service Director as the main client", "before a report is finalised.", topic="agreement of recommendations"),
        S(PLAN, 5, "The plan analyses the different areas of the Council", "carrying out a risk assessment process.", topic="risk-based method"),
        S(PLAN, 5, "The Plan is broken down by Corporate Audits, then by Executive Director, and Service Director.", topic="coverage"),
        S(PLAN, 5, "The key risks involved in that area.", "and the year in which the audit is planned/last audited.", topic="content of each planned audit entry"),
        S(PLAN, 5, "The plan over the three-year period shows the level of resource is approximately in line", "planned programme of work.", topic="resources"),
        S(PLAN, 5, "The Audit Team consists of five staff;", "over the three-year period.", topic="resources"),
        S(PLAN, 5, "The Audit Team has an in-service reportable performance target", "of the audit plan for the year.", topic="coverage target"),
        S(PLAN, 5, "Good practice as stated in CIPFA", "A Fraud Plan is attached at Appendix E.", topic="anti-fraud"),
        S(STRAT, 27, "Such risks are identified through senior management liaison and internal audit", "own assessment of risk.", topic="risk-based method"),
        S(STRAT, 29, "The internal audit team works with the Executive Director (Resources)", "presented to the Governance Committee annually.", topic="risk-based method"),
    ],
    "data_analytics": None,
    "data_analytics_note": "The papers do not state any use of data analytics. See gap data-analytics-approach.",
}

# ---------------- risk themes
RT = []
def rt(f, n, start, end, theme, where):
    RT.append(S(f, n, start, end, id=f"RT-{len(RT)+1:02d}", theme=theme, paper_context=where))

rt(STRAT, 11, "The Medium-Term Financial Strategy MTFS 2024 shows", "especially risk reserves.", "Significant pressure on the Council's finances", "Internal context, para 3.7")
rt(STRAT, 12, "Performance data for 2022/23 and 2023/24 shows", "and housing services.", "High demand – social care", "Internal context, para 3.8")
rt(STRAT, 13, "Pressure on public sector finances", "Financial Support from the Government.", "Pressure on public sector finances", "External context, para 3.11")
src = "Sources of Risk table, para 6.7"
rt(STRAT, 32, "Infrastructure Functioning of transport", "storms, floods and pollution.", "Infrastructure", src)
rt(STRAT, 32, "Politics & Law Effects of change", "decisions.", "Politics & Law", src)
rt(STRAT, 32, "Social Factors Effects of changes", "ability to deliver objectives.", "Social Factors", src)
rt(STRAT, 32, "Technology Capacity to deal", "changing demands.", "Technology", src)
rt(STRAT, 32, "Competition & Markets Affecting", "general market effectiveness.", "Competition & Markets", src)
rt(STRAT, 32, "Customer & Stakeholder", "communication on difficult issues", "Customer & Stakeholder related", src)
rt(STRAT, 32, "Sustainability / Environmental Environmental consequences", "recycling emissions etc.)", "Sustainability / Environmental", src)
rt(STRAT, 32, "Finance Costs, long term", "Financial control, fraud and corruption.", "Finance", src)
rt(STRAT, 32, "People Management Managing changes", "health & safety of staff and users.", "People Management", src)
rt(STRAT, 33, "Contracts & Partnerships Dependency on", "PFI, LSVT and regeneration.", "Contracts & Partnerships", src)
rt(STRAT, 33, "Tangible Assets Security of land", "control of IT hardware.", "Tangible Assets", src)
rt(STRAT, 33, "Reputation Affecting the public standing", "contentious with the public or the media.", "Reputation", src)
rt(STRAT, 33, "Professional Judgement & Activities Risks inherent", "the Human Rights Act.", "Professional Judgement & Activities", src)

# ---------------- scoring method
LIK = [(5, "Certain", "Risk will occur within a 12 month period", None, "100%"),
       (4, "Almost Certain", "Risk is almost certain to occur within a 12 month", "period", "70% - 99%"),
       (3, "Likely", "Risk is likely to occur within a 12 month period", None, "30% - 69%"),
       (2, "Unlikely", "Risk is unlikely to occur within a 12 month period", None, "2% - 29%"),
       (1, "Rare", "Risk is very rare and highly unlikely to occur", "within a 12 month period", "–<2%")]
likelihood_scale = []
for sc, lab, a, b, prob in sorted(LIK):
    item = S(STRAT, 15, a, b, score=sc, label=lab, probability=prob)
    item["definition"] = item["quote"]
    likelihood_scale.append(item)

IMP = [(5, "Critical", "5 Critical > 1% annual", "WBC budget >" + R + "2m",
        "Probable legal challenge with penalties.", "Probable regulatory intervention."),
       (4, "Major", "4 Major 0.25% - 1%", R + "500k " + R + "2M",
        "High possibility of legal challenge.", "High possibility of regulatory intervention."),
       (3, "Medium", "3 Medium 0.1% - 0.3%", R + "175k -500k",
        "Reasonable possibility of successful legal challenge.", "Reasonable possibility of regulatory interest."),
       (2, "Minor", "2 Minor 0.01% 0.1% of", R + "17.5k " + R + "175k",
        "Low possibility of legal challenge.", "Low possibility regulatory interest"),
       (1, "Negligible", "1 Negligible Less than", "budget " + R + "17.5k",
        "Negligible possibility of legal challenge", "or regulatory interest")]
impact_scale = []
for sc, lab, fa, fb, ca, cb in sorted(IMP):
    fin = q(STRAT, 14, fa, fb)
    item = S(STRAT, 14, fa, fb, score=sc, label=lab)
    item["financial"] = fin[len(f"{sc} {lab} "):]
    comp = S(STRAT, 14, ca, cb)
    item["compliance"] = comp["quote"]
    item["compliance_source"] = comp
    impact_scale.append(item)

ROWS = [(5, "Moderate High Extreme Extreme Extreme 5 10 15 20 25"),
        (4, "Moderate High High Extreme Extreme 4 8 12 16 20"),
        (3, "Low Moderate High High Extreme 3 6 9 12 15"),
        (2, "Low Moderate Moderate High High 2 4 6 8 10"),
        (1, "Low Low Low Moderate Moderate 1 2 3 4 5")]
cells = []
for imp, txt in ROWS:
    tok = q(STRAT, 18, txt).split()
    cells.append(S(STRAT, 18, txt, impact=imp, likelihood=[1, 2, 3, 4, 5],
                   labels=tok[:5], scores=[int(x) for x in tok[5:]],
                   note="impact row assigned from the layout text (row label printed at the left of the matrix)"))

bands = [
    S(STRAT, 19, "15 -25 Add to Corporate Risk Register and mitigation action.", None, level="Extreme", rag="Red",
      score_low=15, score_high=25, score_text="15 -25", escalation="Add to Corporate Risk Register and mitigation action.",
      response="Allocate to Executive Director to oversee and Service Director implement agreed actions."),
    S(STRAT, 19, "8-12 Seek assurance that identified controls are effective", None, level="Medium - High", rag="Amber",
      score_low=8, score_high=12, score_text="8-12", escalation="Seek assurance that identified controls are effective",
      response="Allocate to Service Director to put in place Controls Assurance."),
    S(STRAT, 19, "4-6 None Monitor risk", None, level="Moderate", rag=None,
      score_low=4, score_high=6, score_text="4-6", escalation="None", response="Monitor risk"),
    S(STRAT, 19, "Up to 3 None Consider at next annual review", None, level="Low", rag="Green",
      score_low=None, score_high=3, score_text="Up to 3", escalation="None", response="Consider at next annual review"),
]
scoring_method = {
    "usable": True,
    **S(STRAT, 18, "The Council has chosen to divide the rating into bands", "risk appetite levels described above."),
    "method_statement": S(STRAT, 14, "The Council evaluates its identified risks on a five-point scale", "(rated between negligible and critical)."),
    "likelihood_scale": likelihood_scale,
    "likelihood_table_source": S(STRAT, 15, "the likelihood is defined by the following probability of a risk occurring:"),
    "impact_scale": impact_scale,
    "combination": {
        "description": "Figure 1. 5x5 Risk Matrix Assessments: each cell prints a label and a score; transcribed, not computed.",
        **S(STRAT, 18, "The risk score, as illustrated by the risk matrix, triggers a particular type of response"),
        "matrix_cells": cells,
    },
    "bands": bands,
    "bands_table": "Table 4. RAG Levels, Risk Scores, Escalation and Responses",
    "corporate_register_threshold": S(STRAT, 21, "Score 9 or above Significantly impact on the ability to operate and achieve objectives",
                                      score=9, where="Figure 4. Risk Escalation, Corporate Risk Register (CRR) row; Table 4 words CRR entry differently, see D-03"),
    "notes": "See discrepancies D-01 to D-04 for disagreements inside the strategy.",
}

# ---------------- gaps
gaps = [
    {"item": "strategic-risk-register", "status": "exempt, not published",
     "consequence": "The plan cannot align audit risks to the council's own strategic risks, their owners or their scores; "
                    "no strategic risk may be reconstructed from references to it."},
    {"item": "corporate-risk-register", "status": "not among the papers",
     "consequence": "The plan states planned audits link to the Corporate Risk Register, but no register entries are available to cite.",
     **S(PLAN, 5, "The type of audit, setting out any direct links with the Council Strategy and Corporate Risk Register.")},
    {"item": "planned-audits-appendix-d", "status": "named as an appendix but not included in the paper",
     "consequence": "No planned audits, years, scopes, key risks, risk levels or day estimates can be recorded; planned_audits is empty.",
     **S(PLAN, 6, "Appendix D - Internal Audit Plan 2025 to 2028;")},
    {"item": "internal-audit-strategy-appendix-b", "status": "named as an appendix but not included in the paper",
     "consequence": "The audit risk assessment and scheduling method the plan refers to cannot be read.",
     **S(PLAN, 6, "Appendix B - Internal Audit Strategy;")},
    {"item": "anti-fraud-work-plan-appendix-e", "status": "named as an appendix but not included in the paper",
     "consequence": "Planned anti-fraud work (which may touch procurement fraud) cannot be recorded.",
     **S(PLAN, 6, "Appendix E - Anti-Fraud Work Plan 2025/26;")},
    {"item": "agreed-actions-status", "status": "not in the papers",
     "consequence": "No agreed actions with status or target dates are published in the papers, so open or overdue actions cannot be recorded; agreed_actions is empty.",
     **S(PLAN, 5, "Monitoring reports on progress with implementation of agreed audit", "recommendations.")},
    {"item": "assurance-level-definitions", "status": "not in the papers",
     "consequence": "The assurance and implementation opinion levels are printed but not defined, so their meaning cannot be cited from the papers."},
    {"item": "annual-opinion-basis", "status": "not in the papers",
     "consequence": "The papers state that an annual assurance report is produced but not how the annual opinion is formed."},
    {"item": "audit-scope-detail", "status": "not in the papers",
     "consequence": "Completed audits are listed by title and opinion only; procurement relevance is read from titles, and findings and agreed actions cannot be cited."},
    {"item": "data-analytics-approach", "status": "not in the papers",
     "consequence": "The plan's use of data analytics, if any, cannot be recorded."},
]

# ---------------- discrepancies
disc = [
    {"id": "D-01", "description": "The strategy's paragraph 4.3 lists Medium impact as (2); Table 1 prints Medium against impact rating 3.",
     "statements": [S(STRAT, 14, "whether a risk would have a Negligible (1), Minor (2), Medium (2), Major (4), or", "Critical impact(5):"),
                    S(STRAT, 14, "3 Medium 0.1% - 0.3%", "budget")]},
    {"id": "D-02", "description": "Table 4 names the 8-12 band 'Medium - High' (Amber); the Figure 1 matrix labels the cells in that range 'High' and prints no 'Medium - High' label.",
     "statements": [S(STRAT, 19, "Extreme (Red) Medium High"),
                    S(STRAT, 19, "8-12 Seek assurance that identified controls are effective"),
                    S(STRAT, 18, "Moderate High High Extreme Extreme 4 8 12 16 20")]},
    {"id": "D-03", "description": "Table 4 links adding a risk to the Corporate Risk Register to the 15-25 (Extreme) band; Figure 4 states the Corporate Risk Register includes risks that score 9 or above; paragraph 6.3 describes escalation of Red risks for consideration.",
     "statements": [S(STRAT, 19, "15 -25 Add to Corporate Risk Register and mitigation action."),
                    S(STRAT, 21, "Score 9 or above Significantly impact on the ability to operate and achieve objectives"),
                    S(STRAT, 21, "Where risk levels are considered to be extrene (Red) on the risk matrix", "or the Corporate Risk Register.")]},
    {"id": "D-04", "description": "Table 1 prints a Medium financial range of 0.1% - 0.3% and a Major range of 0.25% - 1% of annual budget; the printed ranges share values between 0.25% and 0.3%.",
     "statements": [S(STRAT, 14, "3 Medium 0.1% - 0.3%", "budget"),
                    S(STRAT, 14, "4 Major 0.25% - 1%", "budget")]},
    {"id": "D-05", "description": "The plan's executive summary describes the resource as sufficient for the planned programme; the supporting information describes it as approximately in line with the planned days.",
     "statements": [S(PLAN, 3, "The plan over the three-year period shows the level of resource is sufficient", "planned programme of work."),
                    S(PLAN, 5, "The plan over the three-year period shows the level of resource is approximately in line", "planned programme of work.")]},
]

titles = {ANN: "Internal Audit Plan Update Report (End of March 2025)",
          Q3: "Internal Audit Plan Update Report (End of December 2025)",
          PLAN: "Internal Audit Plan 2025-2028",
          STRAT: "Risk Management Strategy"}
out = {
    "generated_at": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
    "source_documents": [{"file": f, "title": t, "pages": npages(f)} for f, t in titles.items()],
    "audits": A,
    "opinion_basis": opinion_basis,
    "agreed_actions": [],
    "planned_audits": [],
    "audit_approach": audit_approach,
    "risk_themes": RT,
    "scoring_method": scoring_method,
    "gaps": gaps,
    "discrepancies": disc,
}
(ROOT / "outputs" / "history.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
print("written", {k: len(v) for k, v in out.items() if isinstance(v, list)})
