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
2. **المكتب:** ✅ تم: https://claude.ai/artifact/8q7sXPJcpDeX8LRpePF4pE ("الوظائف المتاحة – التقديم")، والسير الأربع مرفوعة كأصول في `output/desk/assets.json`.
3. **اللوحة:** ✅ صارت تبويب "المتابعة" داخل صفحة "الوظائف المتاحة" (واجهة واحدة).
4. **الريبو والفرع:** ✅ تم: `apptawfeer-blip/apply-to-available-opportunity-` و`claude/nice-hypatia-mjjvo6`.
5. **المهام المجدولة:** من `setup/*.txt` في الجلسة الجديدة.

## الإيميل (تحديث 27/11)
الإرسال من إيميل ثانٍ **alsaydhamr77@gmail.com** عبر SMTP من جهاز المستخدم (`scripts/smtp_sender.py`)، والسير الأربع والتوقيع محدّثة به. الإعداد في `docs/smtp_setup_AR.md`. حد الإرسال اليومي مستقل عن الوكيل الأول.

## التشغيل
`pip install openpyxl reportlab arabic-reshaper python-bidi` ثم `python3 scripts/pipeline.py stats`.
انظر `AGENTS_GUIDE_AR.md` لتقسيم الوكلاء.

## الوظائف الشاغرة ومكاتب التوظيف (27/11)
بحث يومي 11:00 بأربعة وكلاء (مواقع التوظيف + التواصل الاجتماعي) ورسائل للمكاتب بالمتبقي من الحد، وإعادة مراسلة المكاتب كل 6 أشهر. انظر `.claude/skills/wazaif/SKILL.md` و`scripts/jobs_tool.py`.
