# مراجعة مستقلة – صفحات التوظيف (careers) – تشغيل 2026-12-12_1105_jobs

المراجع: وكيل مستقل لم يشارك في البحث أو الكتابة. المراجَع: `export/careers__job-2026-12-12-1105-jobs-0{6,7,8}.json` مقابل CLAUDE.md (1–4ب)، `scripts/cv_content.py`، قسم "أسلوب عامر" في SKILL.md، `texts.json`، `new.json`، و`output/applications_log.xlsx`.

## فحص عام للثلاث
- الوقائع كلها من `cv_content.py`: ماجستير امتياز، بكالوريوس تربية خاصة، أكثر من خمس سنوات في الوزارة 04/2018–01/2025، فريق متعدد التخصصات في قطر (بلا مدة)، الاختبارات الرسمية وغير الرسمية، IEP، تخفيض غرفة المصادر 10% (2018–2022)، الدمج الكلي لأول مرة، تدريب المعلمين، دورات تعديل السلوك في عمّان الأهلية والبتراء.
- ورشة ADHD لأولياء الأمور (تقييم ممتاز) في الوثيقة 8 موجودة حرفياً في السيرة ("ADHD workshop for parents using interactive methods – Royal Hall, Amman (rated Excellent)"). صحيحة.
- لا ذكر للدكتوراه. السيرة NoPhD الإنجليزية `/_blob/3a7cabf258226be16924eeca49cbdc62` (= `Amer_AlSaaideh_CV_English_S.pdf` في assets.json)، والاسم الظاهر `Amer_AlSaaideh_CV_English.pdf`. لا جواز ولا هوية ولا صورة مرفقة.
- المسميات والروابط مطابقة لـ new.json (Tes). priority: true في الثلاث. لا شرطات طويلة. لا مجاملة ولا رغبات شخصية. الاسم "Amer Abdeljalil". الترجمة العربية أمينة.
- الفجوات المذكورة صحيحة: ICDL وEnglish Levels 1–3 (British Council) موجودة في السيرة؛ لا CPR ولا IELTS ولا Safeguarding ولا QTS/PGCE ولا Dyslexia بالاسم.

## 6 – Citizens School (Inclusion Mentor، دبي)
- إصلاح: `web_note` كان مقطوعاً ("behaviour and emotional support, ") ← أُكمل من الوصف في new.json ("..., pastoral class role.").
- الموعد 30/12/2026 مع مراجعة أولاً بأول: صحيح. الإعلان يطلب سيرة بصورة حديثة: مذكور كقرار للمستخدم، والصورة لا تُرفق تلقائياً.

## 7 – Kings' School Nad Al Sheba (Inclusion Teacher - KSNAS AY26/27 - Immediate Start)
- تحقق من السجل: الصف 120 بتاريخ 2026-11-30 = "Learning Support Assistant - Secondary" عبر الموقع (Applied). ما كتبه الكاتب صحيح، لا تعديل. (الصف 170 لـ Kings' School Dubai مدرسة أخرى.)
- تعارض الموعد (30/12 في النص، 2/1/2027 في رأس Tes) مذكور، وشرط QTS/PGCE كفجوة رئيسية مذكور.

## 8 – Canadian School Bahrain (Learning Support Teacher)
- "from 2018 to 2025 ... learning disabilities and autism" مطابق للسيرة. شرط 6 سنوات: نحو 7 حسب التواريخ، مذكور بصراحة. لا ادعاء لعسر القراءة في الرسالة.

## الإصلاحات المطبّقة على ملفات التصدير
1. إضافة `note_ar` و`about` و`about_facts` (من texts.json) للثلاث، إذ كان `jobs_tool.py export` يحذفها.
2. سطر تنبيه عربي في بداية `web_note` لكل وثيقة (الموعد، الحدود والفجوات الرئيسية).
3. إكمال `web_note` المقطوع في الوثيقة 6.

## ملاحظة للوكيل الرئيسي
- `_index.json` يشير إلى `output/desk/export/...`، والإصلاحات طُبّقت على ملفات هذا التشغيل `output/runs/2026-12-12_1105_jobs/export/`. ارفع ملفات التشغيل (أو انسخها فوق `output/desk/export`) قبل `ArtifactData batch`.
- لم يُرسل شيء ولم يُلمس المكتب ولا commit.

RESULT: PASS
