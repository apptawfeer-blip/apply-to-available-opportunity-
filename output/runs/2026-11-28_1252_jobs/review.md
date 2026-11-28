# Review – 2026-11-28_1252_jobs (texts.json, 9 cover notes)

Independent reviewer (did not write the texts). Checked against new.json, scripts/cv_content.py, CLAUDE.md, taqdeem SKILL.md (Reviewer checklist + أسلوب عامر) and yesterday's review.

## Overall: PASS (after 2 small fixes)

- All titles match the ads exactly. All notes EN (English ads / international schools), cv NoPhD, no PhD mention.
- BA and MA written separately; only the MA is called Excellent.
- Qatar always general ("I worked in Qatar"), no duration or year.
- No QTS/PGCE/licence/IELTS/attestation/ADEK/referee/start-date claims. The interview line is generic (same as yesterday's accepted notes).
- No invented organisation facts; no em dashes or spam words.
- "used to communicating with parents" (id 3) is supported by CV Skills "Parent Communication" and the ADHD parents workshop.
- "multidisciplinary team" (ids 2, 7, 10), "monitored student progress" (id 10), Al-Mubtakiroun shadow teacher preparation (id 8), 10% reduction (ids 1, 5) all match cv_content.py.
- docs: "certificates" for all, plus "experience" for id 8 (Al-Mubtakiroun autism/shadow-teacher training is directly relevant). Sensible.

Fix: University of Petra was a workshop, not a course. "behavior modification courses" -> "behavior modification training" (ids 7, 8).

## Per id
- 1 PASS – Nexreq/Abu Dhabi; attested degree, UAE equivalency, ADEK flagged in web_note.
- 2 PASS – ADEK teaching qualification and IELTS flagged; 2-year contract noted.
- 3 PASS – PGCE flagged; immediate start, no availability date claimed; parent communication supported by CV.
- 4 PASS – residence, police check, EAL, ECA gaps flagged; Aug 2027 start.
- 5 PASS – PGCE/QTS, EAL, police check flagged; AY 27/28.
- 6 PASS – PGCE/B.Ed and FS/KS1 gaps flagged; LinkedIn duplicate noted.
- 7 FIXED – Petra "courses" -> "training". Specialist SEN school gap and PGCE flagged; lower chance noted.
- 8 FIXED – Petra "courses" -> "training". Entry level/BCBA, no ABA/RBT claim warned.
- 10 PASS – LSA below level, Taaleem account, background checks flagged.

## Notes for the user
- No deadlines in these ads. Most UAE school posts need a teaching qualification (PGCE/B.Ed/ADEK) not in the CV; each is warned in web_note.
