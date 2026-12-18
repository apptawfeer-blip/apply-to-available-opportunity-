# Review of 17 application emails (independent reviewer, 2026-12-18)

All candidate claims checked against scripts/cv_content.py. No PhD, no "السعايدة", no "من الأردن", no signature, no dashes in any body. Qatar line has no year or duration. Organisation facts checked on each source page (sssd.shj.ae list loaded and confirms the category of every Sharjah centre).
Original kept at texts.before_review.json.

| id | org | result | change |
|---|---|---|---|
| 1 | Dynamic Personnel | PASS (after fix) | The org line said "including a school in Doha" (the posting is a maths job in Doha). Changed to what the page says about the agency: "recruits teachers for international schools in the Middle East and Far East." |
| 2 | Doha College | PASS | None. The careers page says "a vibrant, inclusive and ambitious community". It does not mention SEN, but the SEN/Learning Support role fits a British school. |
| 3 | British School Muscat | PASS | None. The page confirms the Inclusion Department, SEN specialists and inclusion assistants. |
| 4 | Sermig Madaba | PASS (after fix) | "Amman Ahliyya University" changed to "Al-Ahliyya Amman University", the name the CV uses. The fact matches the page (ages 6 to 18, therapy, family and teacher training). English is fine for an international organisation. |
| 5 | Lifeway | PASS (after fix) | Same university-name fix. The services and the Ajman/RAK branches match the site. |
| 6 | HK Rehab | PASS (after fix) | Same university-name fix. The services match the site. The site is English only, so English is right. |
| 7 | Creative Therapy | PASS (after fix) | Same university-name fix. The services match the site. |
| 8 | Steps Bahrain | PASS (after fix) | The awkward closing "position, including educational assessment and IEPs" changed to "position at Steps." The fact matches the site. |
| 9 | Merint Sharjah | PASS | None. The listing confirms learning disabilities and counselling centre. English is right because the contact is English-run. |
| 10 | ICSN Amman | PASS (after fix) | The greeting now uses the centre's name: "السادة المركز الدولي لذوي الاحتياجات الخاصة المحترمين". The org line was a long list with a second clause and is now one plain fact: "يقدم مركزكم برامج للتوحد وصعوبات التعلم وتعديل السلوك والتدخل المبكر." |
| 11 | Wings | PASS | None. |
| 12 | Absher | PASS | None. |
| 13 | White Hearts | PASS (after fix) | "بغرفة المصادر 10%" changed to "بغرفة المصادر بنسبة 10%". |
| 14 | Learning Disabilities Specialists | PASS (after fix) | Same 10% fix. |
| 15 | Austin | PASS | None. |
| 16 | Ajyal Creativity | PASS (after fix) | Same 10% fix. |
| 17 | Al-Hekma | PASS | None. |

Notes, not failures:
- Bodies 11, 12, 15 and 17 are identical, and so are 13, 14 and 16. Each goes to a different recipient, and the no-duplicates rule covers WhatsApp only.
- texts.json has no `cv` field. All 17 recipients are schools or centres, so attach the NoPhD CVs (the user's Dec 14 rule: no PhD for schools and centres).
- The EN items have no `subject_ar`/`body_ar`, which the SKILL asks for in the desk.
