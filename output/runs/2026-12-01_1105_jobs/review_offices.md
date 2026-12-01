# مراجعة مستقلة: رسائل المكاتب والوكالات (2026-12-01_1105_jobs)

المراجع لم يشارك في البحث ولا الكتابة. الملفات: `output/desk/export/queue__off-2026-12-01-1105-jobs-01..15.json`.

## فحوص عامة (كل الرسائل الـ15)
- `to` يطابق الإيميل في agencies_1..3.json، والمصدر في `warn` يطابق مصدر البحث: نعم (15/15).
- `verify: "risky"`، و`warn` يبدأ بـ"الإيميل غير مؤكد ... المصدر: <رابط>": نعم (15/15).
- `status: "ready"`، `priority: false`، `office: true`: نعم.
- `send_name` = Amer_AlSaaideh_CV_Arabic.pdf / Amer_AlSaaideh_CV_English.pdf، والإضافي باسم اللغة الأخرى. `cv_url` يطابق assets.json (`_S` لنسخة NoPhD).
- لا شرطة طويلة (—)، لا "from Jordan/من الأردن"، لا دكتوراه في أي نص، لا جواز/هوية.
- كل ادعاء عن عامر موجود في cv_content.py: ماجستير بامتياز، 5+ سنوات، التعليم الدامج وغرف المصادر وIEP وتدريب المعلمين، عمل في قطر، محاضر في جامعة اليرموك، والرسالتان 04/05: الاختبارات الرسمية وغير الرسمية + IEP لكل طالب + الدمج الكلي لأول مرة في مدرسة حكومية (وزارة التربية، السلط).
- `log_tool.py check` بالاسم والإيميل: لا تطابق لأي جهة (تطابق "الوابل لتسويق الكفاءات" مع JobJor تشابه اسم فقط). ولا وجود لها في الدفتر ولا offices_log ولا طابور المكتب.
- الطول 4–6 أسطر، يبدأ بمن أنا، بلا مجاملة أو تخمين عن الجهة.

## إصلاحات أجراها المراجع
- **كل الرسائل الإنجليزية (04–15):** أضيفت `subject_ar` و`body_ar` (ترجمة عربية أمينة) كما في صيغة المكتب (off-2026-11-29-1730-newsources-01).
- **01 JobJor:** التحية كانت "السادة JobJor – Jordanian Job Opportunities Recruitment Co المحترمين" ← "السادة شركة JobJor للتوظيف المحترمين" (body وbody_orig).
- **05 ACA:** "the Special Education Teacher position in the Green Unit at American Creativity Academy" ادعاء غير دقيق (الوحدة الخضراء تابعة لمدرسة الكويت الإنجليزية، والإعلان من شركة سما) ← "the Special Education Teacher (Green Unit) position advertised by American Creativity Academy (SAMA Educational Company)".
- **10 Worldwide Teaching:** "Dear Worldwide Teaching Ltd Team" ← "Dear Worldwide Teaching Team".

## النتيجة لكل رسالة
| # | الجهة | اللغة/السيرة | النتيجة | ملاحظة |
|---|---|---|---|---|
| 01 | JobJor (الأردن) | AR / Full | PASS (بعد إصلاح التحية) | غالباً نفس "تسويق الكفاءات الأردنية" صف 19 في ملف المكاتب (eng@jobjor.com غير موثق، لم يُراسل أبداً)، مذكور في warn. المصدر LinkedIn فقط. |
| 02 | Itqan Al Doha (قطر) | AR / Full | PASS | نطاق الإيميل يختلف عن الموقع، مذكور في warn. لم يُراسل ALETQAN MANPOWER أبداً. |
| 03 | Gulf Education (الإمارات) | AR / NoPhD | PASS | وكالة تخدم مدارس، NoPhD مقبول. |
| 04 | Kuwait English School – Green Unit | EN / NoPhD | PASS | مدرسة دولية: إنجليزي + NoPhD صحيح. |
| 05 | American Creativity Academy | EN / NoPhD | PASS (بعد إصلاح الصياغة) | الإعلان قديم (~229 يوماً)، لذلك priority=false. نفس مجموعة سما مثل 04 (إيميلان مختلفان): يقرر المستخدم إن أراد إرسال الاثنين. |
| 06 | ASQ International | EN / Full | PASS | |
| 07 | Ralph Recruitment | EN / NoPhD | PASS | |
| 08 | Transform Recruitment | EN / Full | PASS | |
| 09 | IBIS Teachers Recruitment | EN / Full | PASS | نطاق الإيميل يختلف عن الموقع (في warn). |
| 10 | Worldwide Teaching | EN / Full | PASS (بعد إصلاح التحية) | |
| 11 | International Teachers Plus | EN / Full | PASS | warn ينبه لخدمة تصديق قد تكون مدفوعة: لا رسوم. |
| 12 | Teach Erudite | EN / NoPhD | PASS | إيميل شخصي لموظف توظيف. |
| 13 | Career Hub International | EN / Full | PASS | |
| 14 | Cactus Recruitment | EN / Full | PASS | warn: خدمة تصديق قد تكون مدفوعة. |
| 15 | Teachers Hub | EN / Full | PASS | |

لا استبعاد. كل الإيميلات غير مؤكدة (لم تُفتح صفحات الجهات ولم يُفحص MX)، وهذا ظاهر للمستخدم في warn وverify قبل الاعتماد.

RESULT: PASS
