# مراجعة مستقلة – تشغيل 2026-12-22_1105_jobs

## 1) النصوص مقابل السيرة (scripts/cv_content.py) والإعلانات
- id 1 (Dubai British School Jumeira، note/note_ar)، id 2 (Sherborne School Qatar، note/note_ar)، id 3 (ARKS، body/body_ar): كل الادعاءات موجودة في السيرة:
  ماجستير التربية الخاصة (امتياز)، بكالوريوس التربية الخاصة (بلا تقدير)، +5 سنوات منسق تعليم دامج ومعلم غرفة مصادر في مدارس وزارة التربية الأردنية، "عملت في قطر" بلا مدة ولا سنة، الاختبارات الرسمية وغير الرسمية + IEP والخطة التعليمية لكل طالب، فئات الإعاقة، تدريب المعلمين العاديين ومعلمي الدمج (id 1)، دورات تعديل السلوك في جامعة عمّان الأهلية وجامعة البتراء (id 2 و3، مسموحة صراحة في CLAUDE.md).
- لا دكتوراه في أي نص (الكلمة الوحيدة المطابقة هي "NoPhD" في حقل cv). السيرة في الثلاث: /_blob/3a7cabf2… = Amer_AlSaaideh_CV_English_S.pdf (NoPhD)، والاسم الظاهر Amer_AlSaaideh_CV_English.pdf.
- المسميات مطابقة للإعلانات في new.json: Primary Inclusion Teacher، Pupil Support Officer (Prep)، Pastoral Care (Primary School) (= "Pastoral Care- Primary School").
- الجملة الوصفية عن الوظيفة في كل رسالة مأخوذة من وصف الإعلان (id 3: تعريف عام للرعاية الطلابية لأن الإعلان بلا تفاصيل؛ لا يدّعي شيئاً عن المدرسة).
- الترجمات العربية أمينة. **إصلاح id 3:** body_ar كان يقول "مدرسة عبد الرحمن كانو الدولية" (كلمة "الدولية" غير موجودة في الاسم الإنجليزي ولا في الإعلان) ويخاطب "فريق التوظيف في مدرسة عبد الرحمن كانو الدولية" بدل "ARKS Recruitment Team"، وفيه شرطة "–" داخل النص ← صار "فريق التوظيف في ARKS المحترم" و"في مدرسة عبد الرحمن كانو في ديار". نفس التصحيح في about.
- لا شرطات طويلة/قصيرة داخل النصوص بعد الإصلاح (فقط في سطر الموضوع حسب القالب).

## 2) رسالة الطابور ARKS (queue__job-2026-12-22-1105-jobs-03.json)
- to = hrvacancies@arks.edu.bh (مطابق لـ new.json ومنقول حرفياً من نص إعلان Tes)، status "ready" (ليس approved)، priority true، lang EN، cv NoPhD، send_name Amer_AlSaaideh_CV_English.pdf، extra_cv_urls فارغة: لا جواز ولا هوية ولا صورة.
- subject/subject_ar وbody/body_ar وabout وabout_facts موجودة؛ تنبيه "لم يُفحص MX للنطاق arks.edu.bh من السحابة" ظاهر في about_facts.
- الإعلان يطلب CV + cover letter: الإيميل نفسه رسالة التغطية ويقول ذلك.
- **إصلاح:** آخر موعد في facts صار "30/04/2027 حسب Tes (نص الإعلان يقول مايو 2027)" لأن وصف الإعلان يذكر مايو 2027.
- `log_tool.py check --email hrvacancies@arks.edu.bh --name "Kanoo"`: لا تطابق. ولا تطابق لـ Sherborne ولا Dubai British School. لا ذكر لـ arks.edu.bh/Kanoo/Jumeira في output/desk قبل اليوم.
- ملاحظة فقط: Sherborne ظهرت سابقاً بوظائف أخرى (HLTA 13/12، Therapy Assistant Qetaf 15/12 كبطاقة موقع)؛ الوظيفة الحالية مختلفة، ليست تكراراً.

## 3) بطاقات التقديم عبر الموقع (careers 01 و02)
- **إصلاح:** كانت بلا note_ar وabout وabout_facts (خلل التصدير المعروف) ← أُضيفت من texts.json بنفس أسماء حقول 12-21 (note_ar، about، about_facts).
- **إصلاح:** أُضيف في أول web_note سطر تنبيه عربي:
  - DBS Jumeira: يُطلب معلم مؤهل برخصة/مؤهل تدريس معترف به، والسيرة لا تذكر رخصة تدريس، ولا خبرة في مدرسة بريطانية؛ مؤهل التربية الخاصة متوفر؛ بوابة Taaleem مع رسالة تغطية؛ آخر موعد 03/04/2027.
  - Sherborne: آخر موعد 02/01/2027 قريب جداً (بعد 11 يوماً) والبدء 10/01/2027؛ تعيين محلي يتطلب إقامة في قطر قابلة للنقل؛ وظيفة رعاية/سلوك أقل من مستواه؛ Tes Quick apply.
- priority true وrank 1/2، المتطلبات والوثائق مطابقة لـ new.json.
- الملفات المصححة (3) نُسخت إلى output/desk/export/ (المسار الذي يشير إليه _index.json). كل ملفات export JSON صالحة.

## 4) أخرى
- الدمج اليدوي لـ DBS (Taaleem + Tes) صحيح: رابط Taaleem، المرجع JB1100022405، وآخر موعد 03/04/2027 من Tes، والرابطان مذكوران في facts.
- لا commit ولا push ولا إرسال ولا كتابة في أي artifact/قاعدة بيانات.

RESULT: PASS
