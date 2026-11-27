# وكيل تقديم عامر – نسخة جهات جديدة

نفس عامر بكل بياناته: السيرة الأربع والشهادات و"أسلوب عامر" وكل القواعد.
الفرق: **جهات إرسال مختلفة**، و**بدون** طابور أو جهات أو تشغيلات من الوكيل الأول.

## ما فيها من عامر
- `CLAUDE.md` + `.claude/skills/taqdeem/SKILL.md` (القواعد وأسلوب عامر كاملاً).
- `cv/` السير الأربع PDF (كامل + NoPhD، عربي + إنجليزي) + الشهادات + الأصول.
- `scripts/cv_content.py` (مصدر السيرة) + `docs/style_edits_log.md` (دروس الأسلوب).
- `output/applications_log.xlsx` = سجل ما أُرسل من الوكيل الأول **لمنع التكرار** (`log_tool.py check` يفحصه). احذفه إن لم ترد ذلك.

## ما هو فارغ (جديد)
- ملفات الجهات `output/targets/*.xlsx` (الأعمدة فقط) ← ضع فيها الجهات الجديدة.
- الدفتر والطابور والتشغيلات والمسودات وحالة التدرّج (يبدأ من 30/يوم).

## ما يجب تغييره
1. **الجهات:** أضفها بـ `python3 scripts/targets_tool.py import --country <X> --file <json>`؛ إن كانت دولاً/أنواعاً مختلفة عدّل `country_weights` في `config/sending_policy.json` و`hire_score`/`lang_for` في `scripts/pipeline.py` وقسم الجهات في CLAUDE.md.
2. **المكتب:** انشر `output/desk/index.html` كـ Artifact جديد بقدرة `db`، وارفع له السير الأربع كأصول (`assets.json` يُملأ من جديد)، وضع رابطه بدل `BoV5qMq37yJHyVii75FZ53` في CLAUDE.md وSKILL.md و`setup/*.txt`.
3. **اللوحة:** أنشئ لوحة جديدة من نوع Dashboard وضع رابطها بدل `K72UnkftTqSLYjh8jq43ZP`.
4. **الريبو والفرع:** بدل `apptawfeer-blip/Job-application-11` و`claude/job-application-profile-nj3oqj`.
5. **المهام المجدولة:** من `setup/*.txt` في الجلسة الجديدة.

## تنبيه Gmail
إن أرسل الوكيلان من نفس الإيميل amer.abdeljalil77@gmail.com فالحد اليومي الآمن مشترك: اجعل مجموع الاثنين ≤ 30 الآن (مثلاً 15 + 15) عبر `email.ramp` في `config/sending_policy.json`.

## التشغيل
`pip install openpyxl reportlab arabic-reshaper python-bidi` ثم `python3 scripts/pipeline.py stats`.
انظر `AGENTS_GUIDE_AR.md` لتقسيم الوكلاء.
