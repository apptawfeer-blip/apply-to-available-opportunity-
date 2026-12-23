# مراجعة مستقلة – تشغيل 2026-12-23_1105_jobs

## 1) النصوص مقابل السيرة (scripts/cv_content.py) والإعلانات
- الأربعة (note/note_ar): كل الادعاءات موجودة في السيرة: ماجستير التربية الخاصة (امتياز)، بكالوريوس التربية الخاصة، +5 سنوات منسق تعليم دامج ومعلم غرفة مصادر في مدارس وزارة التربية الأردنية، "عملت في قطر أخصائي تربية خاصة" بلا مدة ولا سنة (السيرة: Special Education Specialist (Private Practice) – Qatar)، الاختبارات الرسمية وغير الرسمية + IEP، فئات الإعاقة، تدريب المعلمين العاديين ومعلمي الدمج (id 2 و4)، الدمج الكلي لأول مرة في مدرسة حكومية (id 1 و3).
- لا دكتوراه في أي نص. السيرة في الأربع: /_blob/3a7cabf2… (NoPhD الإنجليزية)، والاسم الظاهر Amer_AlSaaideh_CV_English.pdf.
- المسميات مطابقة للإعلانات في new.json (id 1 "Special Education Teacher" اختصار لـ "Special Education Teacher (Native Arabic Speaker)"، مقبول). جملة الوظيفة في كل رسالة مأخوذة من وصف الإعلان، ولا ادعاء عن الجهات.
- الترجمات العربية أمينة. لا شرطات طويلة/قصيرة ولا حشو في note/note_ar/about.
- **إصلاح صغير:** about لـ SZPAB قال "من KG حتى 12" ← "من Pre-KG حتى الصف 12" (كما في الإعلان).

## 2) التصفية (filtered.md)
- 7 ← 6 بعد dedup (Brighton مكرر بين وكيلين) ← 4. استبعاد Brighton College Dubai SENCO (PGCE + NASENCO/NPQSENCO + CPT3A + JCQ) وThe English College SENDCO Primary (قيادية + QTS) معقول. لا وظيفة بالإيميل اليوم، فلا ملفات queue.
- log_tool check: لا تطابق لـ South View ولا SZPAB ولا إيميلها.

## 3) Experts Plus (doc 01)
- `log_tool.py check --name "Experts Plus"` ← صف 99 (رقم 98): 29/11 عبر Website (Workable)، 'Special Education Teacher (Arabic Speaker)'، Bayt 75426911، الحالة Applied. مؤكد.
- **إصلاح:** أُضيف في facts (about_facts) بند أول "تنبيه تقديم سابق" واضح بالعربية، وفي أول web_note سطر تنبيه عربي يقول إنه قد يكون نفس الشاغر و"قرّر أنت".

## 4) بطاقات التقديم عبر الموقع (careers 01–04)
- **إصلاح:** كانت الأربع بلا note_ar وabout وabout_facts (خلل التصدير) ← أُضيفت من texts.json بنفس أسماء حقول 12-22.
- **إصلاح:** أُضيف سطر تنبيه عربي في أول web_note:
  - 01 Experts Plus: تقديم سابق لنفس الوكالة 29/11 + مؤهل تدريس "حيث ينطبق".
  - 02/03 South View: QTS/PGCE إلزامي، لا خبرة بريطانية/ASDAN، آخر موعد 17/01/2027.
  - 04 SZPAB: آخر موعد 02/01/2027 قريب والبدء 04/01/2027، ليست تربية خاصة وأقل من مستواه، المطلوب نموذج + سيرة + رسالة مسيرة وطموح.
- priority true، rank 1–4، المتطلبات والوثائق مطابقة لـ new.json. لا جواز ولا هوية ولا صورة.
- الملفات المصححة (4) نُسخت إلى output/desk/export/ (مسار _index.json)، ومتطابقة مع نسخة التشغيل، وكلها JSON صالح.

## 5) أخرى
- لا commit ولا push ولا إرسال ولا كتابة في artifact/قاعدة بيانات.

RESULT: PASS
