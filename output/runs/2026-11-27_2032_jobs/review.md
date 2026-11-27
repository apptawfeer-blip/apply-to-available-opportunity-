# Review – 2026-11-27_2032_jobs (texts.json, 27 cover notes)

Independent reviewer (did not write the texts). Checked against new.json, scripts/cv_content.py, CLAUDE.md, taqdeem SKILL.md (Reviewer checklist + أسلوب عامر) and wazaif SKILL.md §4.

## Overall: PASS (after fixes)

All titles match the ads. No em dashes, no spam words, no QTS/PGCE/licence claims, no invented organisation facts beyond new.json. Qatar experience is always written generally ("I worked in Qatar"). All notes are English (job ads are in English / international schools). After the fixes below, every note uses cv NoPhD and none mentions a PhD.

Fixes applied to the whole run:
- "a BA and an MA in Special Education (Excellent)" read as if both degrees were Excellent; the BA is "Very Good". Changed to "a BA in Special Education and an MA in Special Education (Excellent)" (ids 1, 4, 8, 10, 15, 19, 20, 30).

## Per id
- 1 FIXED – BA/MA grade wording. Title, facts OK; web_note warns site not opened.
- 3 PASS – licence requirement flagged in web_note; no licence claimed.
- 4 FIXED – BA/MA grade wording. IGCSE not claimed, flagged.
- 5 PASS – PGCE/QTS warning present.
- 6 FIXED – removed "I am available for the January 2027 start" (availability never stated by Amer); web_note now says so. Deadline 11/12/2026 flagged.
- 7 PASS – specialist-SEN-school gap flagged.
- 8 FIXED – BA/MA grade wording. PGCE/B.Ed requirement flagged.
- 9 FIXED – broken sentence "specialist, and Please find" corrected. Deadline 16/12/2026 flagged.
- 10 FIXED – removed "currently a PhD student" and cv Full -> NoPhD (school teaching role via recruiter); BA/MA wording. Fees warning present.
- 12 FIXED – "I also lecture" -> "I also lectured" (Yarmouk post ended 07/2026). PGCE, leadership and residence gaps flagged.
- 13 PASS – PGCE/residence flagged; deadline noted.
- 14 PASS – org facts (Emirati students, first language not English) from new.json.
- 15 FIXED – "planning for the whole ability range" is ad wording, not in CV; replaced with CV wording (plans and strategies suited to the inclusive environment). BA/MA wording. PGCE flagged.
- 16 PASS – "Certified Teacher" gap flagged.
- 17 FIXED – removed "I can provide details of two referees" (no referees in CV); web_note tells user to supply them. 12-hour course detail matches CV.
- 19 FIXED – BA/MA wording. IELTS/TA qualification gaps flagged.
- 20 FIXED – BA/MA wording. Police check/references flagged.
- 21 FIXED – broken final sentence ("by video, and Please find") rewritten. Early-appointment warning present.
- 22 FIXED – removed PhD mention, cv Full -> NoPhD (school teaching post). SEMH gap and Qatar/UAE doubt flagged.
- 23 FIXED – removed PhD mention, cv Full -> NoPhD.
- 24 FIXED – removed PhD mention, cv Full -> NoPhD. MOBAK claim matches CV.
- 25 PASS – university: NoPhD, no PhD in text; 7-year requirement flagged.
- 26 PASS – PGCE/QTS warning present.
- 27 PASS – PGCE/QTS/EYFS warning present.
- 28 PASS – incomplete ad and PGCE/QTS flagged.
- 29 PASS – urgent deadline 29/11/2026 flagged in web_note (tell user now).
- 30 FIXED – BA/MA wording. QTS likely and deadline 09/12/2026 flagged.

## Notes for the user
- Urgent deadlines: id 29 (29/11/2026), id 30 (09/12/2026), id 6 (11/12/2026), id 9 (16/12/2026).
- Many UK/US-curriculum posts may need PGCE/QTS or a teaching licence that is not in the CV; each is warned in web_note.
