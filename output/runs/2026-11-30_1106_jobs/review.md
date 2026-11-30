# Independent review, run 2026-11-30_1106_jobs (2026-11-30)

The reviewer did not write these texts. Sources checked: new.json, texts.json, filtered.md, CLAUDE.md (sections 1–4, 6ب), taqdeem/SKILL.md (Reviewer checklist), wazaif/SKILL.md (texts format), docs/style_edits_log.md, scripts/cv_content.py, output/desk/assets.json, yesterday's review, and `log_tool.py check` for all 8 organisations and careers@hpsbranch.com.

Checks run on every id: texts.json is valid JSON and every id has exactly the 11 fields {id, lang, cv, docs, subject, body, note, about, facts, subject_ar, body_ar}. No PhD, دكتوراه or doctoral appears in any text (the only "PhD" string is the field value `cv: NoPhD`). ids 1 and 3–10 are schools and use cv NoPhD; id 2 (ABA provider) uses cv Full and does not mention the PhD, which is fine. No QTS, PGCE, RBT, BCBA certification or ADEK licence/eligibility is claimed; these words appear only as ad requirements in note/facts/about or as the ad's own wording (BCBA supervisor). Qatar appears only as "I also worked in Qatar as a special education specialist", with no dates. The BA is always written separately from the MA ("a BA in Special Education and an MA in Special Education (Excellent)"), so it is never shown as Excellent. No long dashes (— or –), no spam words, no invented motives. No passport, ID or photo in any docs list. All texts start with "I am Amer Abdeljalil, a special education specialist". All ads are in English and are for international/British/American schools or an English ad on Bayt, so EN is correct.

Candidate claims used across ids, all found in cv_content.py: more than five years as inclusive education coordinator & trainer and resource room teacher in MoE schools; IEP and instructional plan per student; formal and informal assessments; lists of eligible students; full inclusion for the first time in a public school; 10% reduction in resource room enrollment through alternative and creative methods; training general and inclusion teachers; TOT Cambridge; Al-Mubtakiroun behaviour modification, autism teacher and shadow teacher preparation; behaviour modification courses at AAU and Petra; Arabic native. "Built the IEP ... after formal and informal assessment" joins two CV bullets of the same role; accepted (as yesterday).

## Per id

### id 1: Horizon Private School - American Branch, SEN Teacher (Kindergarten, Inclusion). Email. **PASS**
- Subject "SEN Teacher - Kindergarten (Inclusion) | Amer AlSaaideh" uses the full title from the ad description; the ad asks for the position title in the subject. Correct.
- Recipient: new.json apply_email `careers@hpsbranch.com` (jobs_tool sets `to` from apply_email for method email). No earlier send to this address or organisation.
- Body: greeting, who-I-am paragraph, one role line, 3 achievements (IEP, full inclusion, teacher training), "Please find my CV attached." Within 4–6 lines plus bullets. No signature in the body (sig_block adds it).
- School facts (American curriculum, kindergarten inclusion) from new.json. No deadline (posted 22/11). docs [] (ad asks only for CV). Arabic translation faithful.

### id 2: Business Umbrella, ABA Therapist - School / Home Program. Website (note). **PASS**
- Title exact. Deadline 2027-03-29 (open). cv Full; PhD not mentioned (not needed).
- Claims from CV: Al-Mubtakiroun behaviour modification and autism/shadow teacher preparation; behaviour modification courses at AAU and Petra; IEP. No RBT/BCBA claimed. First aid not claimed (flagged in facts as missing).
- docs [] (CV only; cover letter optional = the note). Translation faithful.

### id 3: Jumeira Baccalaureate School (Taaleem), Primary SENCO - August 2027. Website (note). **PASS (see same-school flag)**
- Title exact. No closing date ("Unlimited").
- Claims from CV: eligibility lists, formal/informal assessments, teacher training + TOT Cambridge, full inclusion. No SENCO or leadership title claimed.
- School facts from new.json. docs [] (online profile). Translation faithful.

### id 4: Harrow International School Dubai, ILSA - January 2027 (Year 1 student). Website (note). **PASS (after fix)**
- Deadline 2027-01-22 (open). Claims from CV (IEP, resource room and 10%).
- docs ["certificates"] = ma_certificate, which exists in assets.json; the ad asks for an attested certificate. Acceptable, but the attested copy is the user's matter (see below).
- Fix: title now exact (see fixes).

### id 5: Harrow International School Dubai, ILSA - January 2027 (Year 5 student). Website (note). **PASS (after fix)**
- Same as id 4. Fix: title now exact.

### id 6: Jumeira Baccalaureate School (Taaleem), Inclusion Teacher - January 2027. Website (note). **PASS (see same-school flag)**
- Title exact. Deadline 2026-12-14 (open; may appoint early).
- The school fact (IB World School in Dubai, full time from January 2027) from new.json. Claims from CV (IEP, full inclusion, 10%). No PGCE/QTS claimed. docs []. Translation faithful.

### id 7: Repton Al Barsha, Individual Learning Support Assistant. Website (note). **PASS (URGENT)**
- Title exact. **Deadline 2026-12-09**, the nearest. Claims from CV. docs [] (CV only). Translation faithful.

### id 8: Al Rabeeh School, SENDCO - January Start. Website (note). **PASS**
- Title exact. Deadline 2026-12-17 (open, may recruit early).
- Claims from CV (teacher training + TOT, full inclusion, IEP). No PGCE/QTS or English National Curriculum knowledge claimed.
- docs ["certificates"] = MA certificate; the ad asks for a scanned degree certificate. Photo not attached (user's decision).

### id 9: Kings' School Nad Al Sheba, Learning Support Assistant - Secondary. Website (note). **PASS**
- Title exact. Deadline 2027-01-03 (open). "Arabic is my native language" is in the CV and matches the ad's "Arabic desirable". The note serves as the supporting statement. docs [].

### id 10: Brighton College Dubai, Learning Support Assistant. Website (note). **PASS**
- Title exact. Deadline 2026-12-20 (open). Claims from CV. docs [] (Schrole profile). Translation faithful.

## Fixes made in texts.json (backup: /tmp/claude-0/-home-user-apply-to-available-opportunity-/b56ab269-e2e5-512d-87f1-18464594d264/scratchpad/texts_before_review_1130.json)
1. id 4 note: "Individual Learning Support Assistant (ILSA) - January 2027 (Ref JB1100021757) position" became "Individual Learning Support Assistant (ILSA) - January 2027 (Year 1 student) position (Ref JB1100021757)", so the title matches the ad exactly. body_ar changed the same way ("(Year 1 student) (المرجع JB1100021757)").
2. id 5: the same fix with "(Year 5 student)" and Ref JB1100021758.

## Items the user must handle
- **Same school as yesterday (rule 2):** you applied to Jumeira Baccalaureate School (Taaleem) on 2026-11-29 via the website for "Learning Support Assistant (Inclusion)" (log row 99, Taaleem warned you may be screened out for not living in the UAE). ids 3 and 6 are different roles at the same school. Decide whether to apply to them too.
- **id 7 Repton Al Barsha closes 9/12**, id 6 JBS closes 14/12, id 8 Al Rabeeh closes 17/12 (both say they may appoint early), id 10 Brighton closes 20/12.
- id 1 Horizon: the ad requires ADEK eligibility and a recognised teaching qualification; neither is claimed. MX check of hpsbranch.com was not possible from the cloud, so the address is unverified (it appears in the Teach Away ad).
- ids 4 and 5 Harrow: male only (fits), certificate must be attested by the UAE Embassy and MOFA, UAE residence preferred. The attached MA certificate is not an attested copy.
- id 8 Al Rabeeh: the ad asks for a CV of **at most 2 pages with a recent professional photo**. The current English CV (school version) is 4 pages, and no photo is attached. You decide on the photo; a shorter CV would be needed to meet the 2-page rule.
- id 3 Primary SENCO and id 8 SENDCO ask for leadership/SENCO experience and teaching certification that are not in the CV.
- id 9 Kings': 3 references and police certificates for the last 10 years; the applicant pays relocation and attestation costs.
- id 10 Brighton: complete Schrole profile with 3 references (one from your most recent employer).
- id 2 Business Umbrella: first aid training is required and is not in the CV.

RESULT: PASS
