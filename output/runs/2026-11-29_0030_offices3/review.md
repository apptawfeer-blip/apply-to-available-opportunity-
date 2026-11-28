# Independent review – offices3 (2026-11-29_0030)

Reviewer: independent (did not write the drafts). Scope: 10 drafts `output/desk/export/queue__off-2026-11-29-0030-offices3-01..10.json`.

## Common checks (all 10)
- **CV facts:** every claim is in `scripts/cv_content.py`: MA Special Education, Excellent (85%); 5+ years in inclusive education, resource rooms, IEPs and teacher training (MoE + TOT Cambridge); worked in Qatar (01/2025–01/2026, written with no duration); lecturer at Yarmouk University. No PhD claim and nothing invented.
- **CV attachments:** Full CV, both attached, primary in the message language. EN = `/_blob/21e90d0a0f0c1eef85eecf8f67e60d4e`, AR = `/_blob/41d5745ccdf8bd83f10596c1b0d7a42f`; these match `output/desk/assets.json`. The send names are the clean `Amer_AlSaaideh_CV_English.pdf` / `Amer_AlSaaideh_CV_Arabic.pdf`, with no `_S`.
- **Style:** each draft opens with who he is ("I am Amer Abdeljalil" / "أنا عامر عبد الجليل"). There is no flattery or guessing about the agency, no "from Jordan" and no signature in the body (`send-plan` adds the signature). The body is 4 to 6 lines. There are no em dashes in the bodies (the subjects use an en dash, as in the template) and no spammy words.
- **Role line:** special education / inclusion / learning support (EN), or special education / inclusive education / resource rooms (AR), in the Gulf or Jordan. This fits teacher recruitment agencies.
- **Translations:** each English draft has a faithful Arabic `body_ar` and `subject_ar`.
- **Duplicates:** `log_tool.py check` (email + name, plus the Arabic name for Al-Rayan) found no match for any of the 10. None appears in the ledger, `offices_log.json` or other desk exports. All 10 go to different agencies. "Gulf Recruitment Group" (row 310 in recruitment_offices.xlsx, UAE, no email) is a different organisation from Gulf Recruit (gulf-recruit.com).
- **Addresses:** none is verified, which is expected (see `warn`). Each address domain matches the agency's own website.

## Per message
| # | Agency | To | Lang | Result | Notes |
|---|---|---|---|---|---|
| 01 | Byron Recruitment | teachers@byronrecruitment.com | EN | **PASS** | International agency, so EN. The address comes from Byron's own HireHive job board ("email your CV to"). Byron has advertised an SEN Inclusion role in Abu Dhabi. |
| 02 | TIC Recruitment | enquiries@ticrecruitment.com | EN | **PASS** | International agency, free for teachers. A general inbox; registering on the site is the main route (noted in warn). |
| 03 | IDRAK Talent Acquisition | headhunters@idrak-kw.com | AR | **PASS** | Local Kuwaiti agency, so AR. The domain matches the agency, but the address comes from a job-board intermediary (teast.co), which warn explains. |
| 04 | Skills Provision | enquiries@skills-provision.com | EN | **PASS** | UK agency with a Saudi education desk, so EN. A weaker lead: an inbox on the employer-facing page (noted in warn). |
| 05 | m2r Education | canwehelp@m2reducation.com | EN | **PASS** | UK agency placing staff in Saudi Arabia, so EN. Some of its ESL listings ask for native English speakers, but those are role-specific. It also hires for primary and other roles, so it is not Western-passport-only. The source is the English UK directory (warn). |
| 06 | الريان للتوظيف / Al-Rayan | info@alrayanjobs.com | AR | **PASS** | Local Jordanian agency, so AR. The address is on its own contact page. Warn already tells the user to pay no Premium fee. |
| 07 | Awsat East | info@awsateast.com | AR | **PASS** | A Dubai-based Gulf agency, so AR under the local rule. Both CVs are attached. If the user sees it as an international-school recruiter, EN is also acceptable. |
| 08 | Career Pro | recruitment@careerpro.ae | AR | **PASS** | Dubai agency, so AR. The address comes from its Facebook page and the site lists info@careerpro.ae; same domain, explained in warn. Its teacher page covers SEN roles. |
| 09 | SA Recruitment | info@sa-recruitment.com | EN | **PASS (caution)** | Cape Town agency that sends teachers to the Middle East (The National). No nationality limit is stated, so it is not evidently Western-passport-only, but it mainly places South African teachers. Warn already says this. I could not fetch the site to check (host blocked in this environment). |
| 10 | Gulf Recruit | info@gulf-recruit.com | EN | **PASS (caution)** | Based in South Africa, places teachers in the Gulf. No nationality limit is stated. The contact page prefers its form (warn). I could not fetch the site (host blocked). |

## Fixes applied
None needed.

## Overall
**PASS – 10/10.** All addresses are unverified and are for the user to decide (warn shown on each). 09 and 10 have the lowest likely fit (they place mainly South African teachers).
