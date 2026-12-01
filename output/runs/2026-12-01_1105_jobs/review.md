# Review: 2026-12-01_1105_jobs (independent reviewer)

Checked texts.json against new.json, scripts/cv_content.py, applications_log.xlsx, jobs_seen.json, output/jobs/job_sites.xlsx and output/desk/assets.json.

Common checks, all 5 messages:
- CV facts verified in cv_content.py: BA and MA in Special Education (MA Excellent), 5+ years as inclusive education coordinator/trainer and resource room teacher at the Jordanian MoE (04/2018 to 01/2025), IEP and instructional plan, formal/informal assessments, lists of eligible students, teacher training, full inclusion for the first time in a public school, 10% reduction in resource room enrollment (2018-2022), the research study on enrollment problems, and TOT from Cambridge.
- All are schools, so cv = NoPhD and the notes are in English (international/British/QF schools). No PhD, no "from Jordan". Qatar experience is generic ("I also worked in Qatar"). No em or en dashes. No QTS, licence, IB or leadership claims. No passport/ID. docs = [] everywhere, which is correct because no ad asks for certificates at the application stage.
- Titles match the ads exactly. Each note has one factual line about the role, taken from the ad. body_ar is a faithful translation.
- Missing requirements are flagged honestly in facts.
- Teach Away account claim (id 1) is supported: job_sites.xlsx row 7 lists Teach Away with alsaydhamr77@gmail.com and status "مكتمل".

Per message:
- id 1 Al Shomoukh International (SEN Teacher, Muscat): PASS. No deadline, posted 30/11. QTS/licence (essential) is flagged as missing.
- id 2 BISR (Support for Learning Teacher Primary, Riyadh): PASS after fix. Deadline 9/12 has not passed. FIXED: added a duplicate warning to facts. Log row 106 (29/11, Inteachers) covers the Senior School post and says "and also Primary School at the same link", so the user should check Inteachers before applying again. The missing UK-recognised qualification is flagged.
- id 3 Qatar Academy Al Khor (Special Education Teacher - Middle School): PASS. Deadline 27/02/2027. The missing licence and the 5 years at an IB school are flagged.
- id 4 Downe House Muscat (Head of Learning Support): PASS. Deadline is tomorrow, 2/12, and the school may appoint early (urgent, flagged). The TOT Cambridge claim is in the CV. The missing teaching qualification and leadership experience are flagged. References and police clearance are listed for the user to prepare.
- id 5 JESS (Associate Headteacher for Inclusion, Dubai): PASS after fix. Deadline 3/01/2027. FIXED: added a note to facts that the user already applied to JESS on 29/11 for a different role (Head of Inclusion, log row 114). This is the same organisation but not a duplicate application. Weak fit, flagged honestly. The note says the JESS application form is attached, so the user must fill it in first (listed in facts).

RESULT: PASS
