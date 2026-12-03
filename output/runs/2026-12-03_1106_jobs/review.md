# Review: 2026-12-03_1106_jobs (independent reviewer)

I checked texts.json (ids 1, 2, 3) against new.json, scripts/cv_content.py, output/desk/assets.json and output/applications_log.xlsx, using the taqdeem Reviewer checklist, the أسلوب عامر rules, CLAUDE.md sections 1, 4 and 6ب, and wazaif section 4.

`log_tool.py check` found no match for any of these: Al Jazeera Academy / Ta'allum / recruitment@taalumgroup.com, Ambassador School / Bridge Education / hrm@bridgeeducation.com, and Kings' School Dubai.

## id 1: Learning Support Teacher (August 2027 start), Al Jazeera Academy, Doha (website)
- The title matches the ad word for word. The text is in English, which suits a British-curriculum school. It uses the NoPhD CV and never mentions a PhD.
- It uses one fact from the ad ("in-class support and specialist help for pupils with SEN"), with no flattery.
- Every claim is in the CV: BA and MA (Excellent), 5+ years as MoE coordinator, trainer and resource-room teacher, IEP and instructional plan after formal and informal assessment, full inclusion achieved in a public school, and training of general and inclusion teachers. Qatar is mentioned in general terms only. It does not say "from Jordan", has no em dashes, and claims no QTS or licence. The facts note openly that Amer has no teaching licence.
- Docs: `certificates` (the MA certificate) is in assets.json and the ad asks for certificates. No passport or ID is attached.
- The deadline is 2027-07-30, so it is still open. The note ends with a sign-off, which is fine because it is pasted text and no signature is added automatically.
- **PASS**

## id 2: Special Education Teacher (Special Educator), Ambassador School Dubai (email)
- The address hrm@bridgeeducation.com matches new.json apply_email exactly. The subject is "Special Education Teacher (Special Educator) | Amer AlSaaideh", which is the title from the ad.
- The text is in English and uses the NoPhD CV, with no PhD mention. The ad asks for the CV only, and docs=[] is correct.
- It uses one fact from the ad (inclusive practice and differentiated learning). All three bullets are in the CV word for word (full inclusion, resource-room enrollment down 10% in 2018-2022, IEP). Qatar is mentioned in general terms only. It does not say "from Jordan" and has no em dashes. The "2018-2022" range uses a plain hyphen.
- No signature is written in the body, which is correct: the signature is added at send time (wazaif section 3).
- Length: 2 short paragraphs plus 3 bullets. That is above the strict 4–6 lines, but it follows the wazaif job-email format (2–3 CV achievements), so I accept it.
- subject_ar and body_ar are faithful translations.
- No deadline is stated. The MX check could not run here because DNS tools and dns.google are blocked in this cloud environment. The address does appear in the ad itself.
- **PASS**

## id 3: Learning Support Assistant (LSA 1:1), Key Stage 1, Kings' School Dubai (website)
- The title matches the ad. The text is in English, uses the NoPhD CV and never mentions a PhD.
- It uses one fact from the ad (supporting a non-verbal child with ASD in KS1 from January 2027).
- Every claim is in the CV: ASD students in MoE work, a multidisciplinary team in Qatar, individualized programs and IEP, the Al-Mubtakiroun training (behavior modification, ASD teacher preparation), and behavior modification courses at AAU and Petra. Nothing about AAC or visual supports is claimed, and the facts flag that gap honestly.
- Docs: `certificates`, because the ad asks for attested certificates. No passport or ID is attached.
- The deadline is 2026-12-06, which has not passed but is 3 days away. It is marked urgent in the facts and the user must be told right away.
- Small fix applied: the facts cited the earlier Kings' Nad Al Sheba application as "row 121". I changed it to log no. 120 to match applications_log.xlsx. It is a different school, so this is not a duplicate.
- **PASS**

## Notes for the main agent
- Tell the user now about id 3's deadline (6 Dec).
- The MX check for bridgeeducation.com could not be run in this environment.

RESULT: PASS
