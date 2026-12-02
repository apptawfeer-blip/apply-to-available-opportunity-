# Review – 2026-12-02_1106_jobs (independent reviewer)

Checked texts.json ids 1,2,3,4,6 against new.json, scripts/cv_content.py, taqdeem Reviewer checklist and "أسلوب عامر", CLAUDE.md §1/§4/§6ب, wazaif §4. Today 2026-12-02.

Common to all five:
- Web/LinkedIn applications (`note`, no email); EN for international schools; cv NoPhD; no PhD/doctoral wording anywhere.
- Opens with "I am Amer Abdeljalil, a special education specialist"; no "from Jordan"; Qatar line generic ("I also worked in Qatar as a special education specialist"), no duration/year.
- BA + MA (Excellent), 5+ years as inclusive education coordinator/trainer and resource room teacher (MoE 04/2018–01/2025): all in CV.
- No em dashes; no spam words; no QTS/licence/SENCO-title claims; no passport/ID; docs [] (nothing requested exists in assets.json beyond the CV).
- "Built the IEP and instructional plan ... after formal and informal assessment" merges two real CV bullets (assessments + IEP); accepted.
- body_ar faithful translations.
- `log_tool.py check --name` returned no match for each org.

| id | Org / title | Deadline | Verdict |
|---|---|---|---|
| 1 | Queen Elizabeth's School, Dubai Sports City – Inclusion Teaching Assistant - August 2026 Start | 2027-02-09 | PASS. Title matches ad; fact (reports to Director of Inclusion, in-class/small-group support) from ad; 3 achievements in CV (Petra described as training course, per CLAUDE.md wording). Start-year discrepancy flagged in facts. |
| 2 | British School Dhahran (ISG) – Learning Support Teacher | 2026-12-08 (urgent) | PASS. MTSS fact from ad; eligibility lists, assessments, IEP, 10% reduction all in CV. Teaching-qualification gap honestly flagged in facts. |
| 3 | American School Dhahran (ISG) – Learning Support Teacher (Elementary) | 2026-12-05 (very urgent) | PASS. Pull-out/inclusion fact from ad; IEP, full inclusion, teacher training in CV. ICDL fact verified in CV. |
| 4 | Rushmore American School – SENCO - August 2027 | 2027-01-09 | PASS. Does not claim SENCO title; full inclusion, teacher training + TOT Cambridge, research study on resource-room enrollment all in CV. Curriculum/SPEA gaps flagged honestly. |
| 6 | Arcadia Global School – Learning Support Assistant – January 2027 Start (hyphen for en dash, acceptable) | 2026-12-11 | PASS after fix. Fixed: removed "and the completed application form attached" (form not yet completed; unverifiable claim) in note and body_ar; corrected log row reference 113 -> 114 (Arcadia British School, 2026-11-29, different school, not a duplicate). |

Fixes applied directly in texts.json: id 6 only (above).

RESULT: PASS
