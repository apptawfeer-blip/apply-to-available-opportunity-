# Review – 2026-11-29_0000_offices2 (independent reviewer)

Checks: CV facts (scripts/cv_content.py), PhD/CV version and blobs, language, role fit, Amer style, duplicate check (log_tool.py check + ledger/desk grep). Email addresses are unverified (warn field), accepted by the user for review; DNS/MX cannot be resolved from this sandbox, so no MX result.

Facts used in all bodies, all present in the CV: MA Special Education (Excellent, 85%), 5+ years, inclusive education, resource rooms, IEPs, teacher training, worked in Qatar (no duration), lecturer at Yarmouk University. No PhD mentioned anywhere. No signature in body, no em dashes, no spam words, 4–6 lines.

| # | Organisation | To | Result | Notes |
|---|---|---|---|---|
| 01 | Footprints Recruiting | recruiting@footprintsrecruiting.com | PASS | Agency, EN + faithful AR translation, Full CV EN (21e9…) + AR (41d5…), clean send names. Gulf/Jordan roles. No prior send. Domain matches org. |
| 02 | Teacher Horizons | info@teacherhorizons.com | PASS | Same as 01. Domain matches org. No prior send. |
| 03 | anzuk Education | international@anzuk.education | PASS | Same as 01. Domain matches org. No prior send. |
| 04 | رواج للموارد البشرية / Rawaj-HCM | career@rawaj-hcm.com | PASS | Local agency → Arabic, Full CV AR primary + EN extra. "درّست في جامعة اليرموك" matches CV. Domain matches org (source page dated 2023, noted in warn). No prior send. |
| 05 | MIS Qatar | jobs@misqatar.com | PASS | International school → EN, NoPhD, English_S (3a7c…) + Arabic_S (060c…) blobs, send names without _S. Role: special education teacher / learning support / inclusion at the school. Faithful AR translation. Domain plausibly the school's; unverified (aggregator source) as noted in warn. No prior send. |
| 06 | Royal Britannia (روضة للاحتياجات الخاصة) | hrjobsinkwt@gmail.com | PASS (with fix) | Kindergarten/school → NoPhD, _S blobs correct, send names clean, EN (British-branded) with AR translation. Gmail address comes from a Tes ad for this employer (not clearly another organisation); unverified as noted in warn. **Fix applied:** "role at your school" → "role at Royal Britannia" (it is a nursery, not a school), AR "في مدرستكم" → "لديكم في Royal Britannia". No prior send. |

**Overall: PASS (6/6)** – one small wording fix applied to 06.
