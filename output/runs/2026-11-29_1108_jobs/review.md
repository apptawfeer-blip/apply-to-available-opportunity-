# Independent review, run 2026-11-29_1108_jobs (2026-11-29)

The reviewer did not write these texts. Sources checked: new.json, texts.json, filtered.md, CLAUDE.md, taqdeem/SKILL.md (Reviewer checklist and "أسلوب عامر"), wazaif/SKILL.md section 4, docs/style_edits_log.md, scripts/cv_content.py, output/desk/assets.json, output/drafts/signature.json, scripts/drafts_tool.py sig_block, and `log_tool.py check` for all 6 organisations (no earlier sends found).

Checks run on every id: JSON is valid, and every id has all 11 fields {id, lang, cv, docs, subject, body, note, about, facts, subject_ar, body_ar}. No PhD, دكتوراه or doctoral appears in any text, and cv = NoPhD for all six (all are schools). No QTS, PGCE or licence is claimed. Qatar experience is written only as "worked in Qatar" with no dates. There are no long dashes (—) or spam words. No passport, ID or photo is attached. Language is EN for all six (international or British schools, and the ads are in English).

## Per id

### id 1: Nord Anglia International School Al Khor, Teaching Assistant (Primary). Website (note). **PASS**
- The title matches the ad exactly. The deadline is 2026-12-17 (open).
- Candidate claims match the CV: BA and MA in Special Education, MA Excellent; more than five years as a resource room teacher at the Ministry of Education; Qatar work in general terms; the 10% reduction in resource room enrollment; behaviour modification courses at AAU and Petra.
- The school fact (primary pupils with learning or behavioural difficulties and EAL learners, one to one and in small groups) comes from new.json.
- docs is [] because the ad asks only for a CV and references. This is correct.
- Fix applied: the degree wording was ambiguous (see fixes).

### id 2: Newton British Academy, Barwa Campus, Special Educational Needs Teacher (Aug 2027). Email. **PASS**
- The subject title matches the ad title exactly. The recipient is taken from new.json apply_email `rbaybekman@nbabarwa.com` (jobs_tool export sets `to` from apply_email), and that address appears in the ad text. The deadline is 2027-06-30 (open).
- The body has a greeting, a who-I-am paragraph, one role line, 3 achievements from the CV (IEP after formal and informal assessment, full inclusion for the first time in a public school, resource room and 10%) and a closing. It is about 5 lines plus the list, so within the 4–6 line limit. There is no signature or closing in the body; sig_block adds "Kind regards" and the signature.
- PGCE and secondary-level experience are not claimed. They are only listed in facts as ad requirements.
- subject_ar and body_ar are faithful translations.
- Fix applied: the degree wording (see fixes).

### id 3: Al Rayaheen Charter School (Bloom Education), Head of Inclusion - January 2027. Website (note). **PASS**
- The title matches exactly. The deadline is 2026-12-31 (open).
- The claims match the CV: inclusive education coordinator and trainer and resource room teacher; teacher training; TOT Cambridge; full inclusion; eligibility lists; formal and informal assessments; the ADHD workshop for parents.
- The ADHD sentence is a 4th fact outside the 3-item list. It is real, and it ties to the ad's "training for families". It is acceptable, and the user may remove it.
- School facts come from the ad description. docs is [] because the CV goes via the Schrole form.

### id 4: Arcadia British School, Teaching Assistant - Primary SEN Department - January 2027 Start. Website (note). **PASS**
- The title matches exactly. The deadline is 2026-12-31 (open).
- The claims match the CV, including resource room teacher 2018–2025. These are Jordan dates, which is allowed; there are no Qatar dates.
- docs = ["certificates"] gives ma_certificate, which exists in assets.json. The ad asks for copies of qualification certificates, so this is correct.
- Fixes applied: the degree wording; and the `about` field said "مدرسة بمنهج بريطاني" (British curriculum), which new.json does not state. It now describes the school only by name and city.

### id 5: JESS Jumeirah Primary, Head of Inclusion at JESS Jumeirah Primary School. Website (note). **PASS**
- The title matches exactly. The deadline is 2027-01-03 (open).
- The claims match the CV: coordinator and trainer; multidisciplinary team in Qatar; teacher training on inclusive strategies; TOT; full inclusion; IEP. There is no claim of leading a team, and no KHDA claim.
- The Oasis department fact comes from new.json. docs is [] (Schrole).

### id 6: Cranleigh Abu Dhabi, Inclusion Assistant - January 2027. Website (note). **PASS (URGENT)**
- The title matches exactly. **The deadline is TODAY, 2026-11-29.** It still counts as open, with rolling review.
- The claims match the CV, and "Arabic is my native language" is in the CV. ADEK Level 5 is not claimed.
- docs is [] because the ad does not specify documents.

## Fixes made in texts.json (backup: /tmp/claude-0/-home-user-apply-to-available-opportunity-/b56ab269-e2e5-512d-87f1-18464594d264/scratchpad/texts_before_review.json)
1. ids 1, 2, 4 (note/body): "I hold a BA and an MA in Special Education (Excellent)" became "I hold a BA in Special Education and an MA in Special Education (Excellent)". The old wording implied the BA was also Excellent; the CV says the BA was Very Good.
2. ids 1, 2, 4 (body_ar): "أحمل بكالوريوس وماجستير في التربية الخاصة (امتياز)" became "أحمل بكالوريوس في التربية الخاصة وماجستير في التربية الخاصة (امتياز)", for the same reason.
3. id 4 (about): "مدرسة أركاديا البريطانية في دبي مدرسة بمنهج بريطاني." became "مدرسة أركاديا البريطانية (Arcadia British School) مدرسة في دبي.", because the curriculum is not in new.json.

## Items the user must handle
- **id 6 Cranleigh closes TODAY (29/11).** Apply today via staff.cranleigh.ae/recruitment/vacancies/.
- id 2 Newton British Academy: the ad requires a **professional photo** and **two referees**, and says incomplete applications are not considered. The photo is not attached; you decide whether to add it. You can add the referees' names and contact details in place of "can be provided on request". The ad requires "PGCE or equivalent" and secondary-level SEN experience, which are not in the CV. The MX check of nbabarwa.com was not possible from the cloud, so it is unverified.
- id 1 Nord Anglia: the portal asks for **details of three professional references**, and a criminal record check for the last 10 years. You must provide both.
- id 3 Al Rayaheen and id 5 JESS: Schrole account and online form (apply together via "تقديم ويب"). JESS asks for police clearance at the offer stage.
- id 4 Arcadia: there is an **application form** to fill on Schrole. The note serves as the cover letter, and the MA certificate is attached. The BA certificate is not in the available documents.

RESULT: PASS
