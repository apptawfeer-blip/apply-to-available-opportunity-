# مراجعة مستقلة: 2026-12-05_1105_jobs

المراجع لم يشارك في البحث ولا الكتابة. المراجَع: `export/careers__job-2026-12-05-1105-jobs-01..04.json` (وظائف LinkedIn/الموقع) و`export/queue__off-2026-12-05-1105-jobs-01..05.json` (إيميلات وكالات). المراجع: CLAUDE.md، قائمة Reviewer و"أسلوب عامر" في taqdeem/SKILL.md، الخطوة 4 في wazaif/SKILL.md، `scripts/cv_content.py`، `output/desk/assets.json`، `new.json`، `agencies_1..3.json`، `offices_selection.json`.

## فحوص عامة (الملفات التسعة)
- `log_tool.py check` بالاسم (والإيميل للوكالات): لا تطابق لأي جهة. لا وجود لها في الدفتر ولا offices_log ولا طابور المكتب المتزامن. jobs_seen يحوي الوظائف الأربع بتاريخ اليوم فقط (أضافها dedup في هذا التشغيل).
- لا شرطة طويلة (—)، لا "from Jordan/من الأردن"، لا دكتوراه/PhD في أي نص، لا جواز ولا هوية في المرفقات.
- كل ادعاء عن عامر موجود في cv_content.py (بكالوريوس وماجستير بامتياز، 5+ سنوات في مدارس الوزارة منسقاً ومدرباً للتعليم الدامج ومعلم غرفة مصادر، عمل في قطر ضمن فريق متعدد التخصصات، الاختبارات الرسمية وغير الرسمية، IEP لكل طالب، الدمج الكلي لأول مرة في مدرسة حكومية، خفض الالتحاق بغرفة المصادر 10% (2018–2022)، إعداد معلمي الظل والتوحد في المبتكرون، دورات تعديل السلوك في عمّان الأهلية والبتراء، العربية لغة أم).
- السير: كل الرسائل لمدارس أو وكالات تخدم مدارس ← NoPhD (`_S`) بعد الإصلاح. `send_name` نظيف دائماً (Amer_AlSaaideh_CV_English.pdf / Arabic.pdf بلا `_S`). الرسائل الإنجليزية سيرتها الأساسية إنجليزية، والعربية للعربية.
- الوكالات: `status: ready`، `priority: false`، `verify: risky`، `office: true`، و`warn` يذكر أن الإيميل غير مؤكد ويذكر رابط المصدر المطابق لـ agencies_*.json.
- الوظائف: المسمى مطابق حرفياً لـ new.json، المرفق المطلوب CV فقط (لا وثائق إضافية)، المواعيد: Aldenham 2026-12-15 (بعد 10 أيام)، ASD 2027-01-30، والباقي بلا موعد ومنشور خلال آخر 6 أيام.

## إصلاحات أجراها المراجع
1. **careers-01 iCademy:** "Trained ... teachers to work with students with learning disabilities, autism and ..." ← حُذفت "learning disabilities" لأن بند التدريب في السيرة يذكر (العقلية، التوحد، السمعية، البصرية، الحركية) فقط.
2. **careers-02 Waad:** "delivered behavior modification training for children" (قد تُفهم تدريب الأطفال) ← "delivered training on behavior modification for children with disabilities and learning difficulties" كما في السيرة.
3. **careers-03 Aldenham:** "Led inclusion in my school" ← "Coordinated inclusive education" (المسمى في السيرة منسق)؛ و"lists of students eligible for support" ← "eligible for resource room and inclusive education services" كما في السيرة.
4. **queue-01 الرواد:** الرسالة تطلب الترشيح "لدى المدارس والمراكز" فهي وكالة تخدم مدارس ← `cv: NoPhD`، `cv_url` = Arabic_S، والإضافي English_S (كان Full).
5. **queue-04 Education 1st:** توظّف معلمين لمدارس دبي ومسقط ← `cv: NoPhD`، `cv_url` = English_S، والإضافي Arabic_S (كان Full).
6. **queue-03 Worldteachers:** "Worldteachers has recruited SEN and learning support teachers for international schools in Jeddah" مبالغة (المصدر إعلان واحد) ← "has advertised an SEN and Learning Support Teacher role for international schools in Jeddah" (body وbody_orig). وأضيف إلى `warn` أن roddy@ إيميل المدير التنفيذي والصفحة توجّهه للمدارس. التحية "Dear Mr Hammond" صحيحة: المصدر يذكر "CEO and Founder Roddy Hammond at roddy@worldteachers.net".
7. **queue-02..05 (إنجليزي):** كانت `subject_ar`/`body_ar` فارغة ← أضيفت ترجمة عربية أمينة بنفس الفقرات.

ملاحظة: الإصلاحات في ملفات التصدير فقط؛ `texts.json` و`offices_texts.json` لم تُعدَّل، فإن أُعيد التصدير يجب إعادة تطبيقها.

## النتيجة لكل ملف
| الملف | الجهة | اللغة/السيرة | معلومة الجهة / المسمى | النتيجة |
|---|---|---|---|---|
| careers-01 | iCademy Middle East (دبي) | EN / NoPhD | Inclusion Support Learning Coach (for January 2027) مطابق | PASS (بعد إصلاح 1) |
| careers-02 | Waad Academy Schools (جدة) | EN / NoPhD | Shadow Teacher - Part time مطابق | PASS (بعد إصلاح 2) |
| careers-03 | Aldenham Prep Riyadh | EN / NoPhD | Head of SENCo مطابق؛ يغلق 15/12؛ يطلب QTS أو ما يعادلها (ليست لدى عامر، للمستخدم أن يقرر) | PASS (بعد إصلاح 3) |
| careers-04 | American School of Dubai | EN / NoPhD | High School Learning Support Teacher مطابق؛ يطلب رخصة تدريس سارية (للمستخدم)؛ "Arabic is my native language" صحيح من السيرة | PASS |
| queue-01 | مجموعة الرواد للتوظيف (عمّان) | AR / NoPhD | ترخيص القنصلية السعودية: من مقتطف صفحة بالموقع؛ نطاق الإيميل يختلف عن الموقع (في warn) | PASS (بعد إصلاح 4) |
| queue-02 | Prism 7 Education (دبي) | EN / NoPhD | توظّف LSAs ودعم SEN/POD في مدارس دبي وأبوظبي والشارقة: مطابق للمصدر | PASS (بعد إصلاح 7) |
| queue-03 | Worldteachers Recruitment | EN / NoPhD | إعلان SEN & Learning Support لمدارس دولية في جدة: مطابق بعد التصحيح | PASS (بعد إصلاح 6، 7) |
| queue-04 | Education 1st Recruitment | EN / NoPhD | معلمون لمدارس دبي ومسقط: مطابق؛ المصدر دليل خارجي (edarabia) مذكور في warn | PASS (بعد إصلاح 5، 7) |
| queue-05 | SMART SPS (Teaching Jobs UAE) | EN / NoPhD | توظّف لمدارس الإمارات: مطابق | PASS (بعد إصلاح 7) |

كل إيميلات الوكالات غير مؤكدة (لم تُفتح صفحات الجهات ولم يُفحص MX)، وهذا ظاهر للمستخدم في warn وverify قبل الاعتماد.

RESULT: PASS
