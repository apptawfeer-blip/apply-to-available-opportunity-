# مراجعة رسائل مكاتب التوظيف – 2026-11-27_2032_jobs

مراجع مستقل. المراجع: `scripts/cv_content.py`، CLAUDE.md (§4 وأسلوب عامر)، قائمة المراجع في `.claude/skills/taqdeem/SKILL.md`، `output/jobs/recruitment_offices.xlsx`.

**النتيجة العامة: FAIL كما وُلّدت ← PASS بعد الإصلاح (21 رسالة باقية من 30، حُذفت 9).**

## مشاكل القالب (أُصلحت في `scripts/jobs_tool.py`)
1. اللغة: القالب يكتب بالإنجليزية فقط إذا كانت الدولة `International`، فخرجت رسائل الوكالات الدولية (SeekTeachers، Edvectus، Teach Away) ومدرسة IB بالعربية. الآن `_office_kind` يجعلها إنجليزية حسب الاسم/الموقع/النوع.
2. التحية: "السادة SeekTeachers (قطر)" و"Teach Away" بينما الإيميل لـ Edvectus. الآن `_office_name` يحذف ما بين القوسين ويأخذ الجزء العربي للعربية والإنجليزي الأخير للإنجليزية.
3. تخمين عن الجهة: "لدى المدارس والمراكز التي تتعاملون معها" (EN: "with your client schools and centres"). صارت "في الأردن أو الخليج" / "in the Gulf or Jordan"، وصُحح "if you consider" إلى "if you would consider".
4. التكرار: نفس الإيميل مدرج تحت عدة دول (jw@seekteachers.com ×5، zayd@ ×2، teacher@edvectus.com ×3، info@mol.gov.jo ×2) فكان سيُرسل له أكثر من مرة. `offices()` يمنع الآن تكرار الإيميل نفسه في الاختيار.
5. صفوف "مرجع" (دليل وزارة العمل) لا تُختار (`_office_rows`).
6. المدارس داخل ملف المكاتب تأخذ سيرة `NoPhD` في السيرتين، ورسالة تقديم لمدرسة.

## الحقائق
كلها من السيرة: ماجستير امتياز، خبرة +5 سنوات (2018 حتى الآن)، التعليم الدامج وغرف المصادر وIEP وتدريب المعلمين، "عملت في قطر" بلا مدة، محاضر في جامعة اليرموك. لا ذكر للدكتوراه في أي نص. لا توقيع داخل النص (يُضاف تلقائياً). الطول 4–5 أسطر. يبدأ بمن أنا، والاسم "عامر عبد الجليل".

## لكل رسالة
| # | الجهة | الإيميل | النتيجة |
|---|---|---|---|
| 01 | الخليج لتوظيف الكفاءات | marketing@gulfskilled.com | PASS (AR، سيرتان) |
| 02 | الوابل | info@alwabel.net | PASS |
| 03 | الوابل | application@al-wabel.net | PASS – تنبيه: رسالة ثانية لنفس الشركة على نطاق آخر |
| 04 | SeekTeachers | jw@seekteachers.com | PASS بعد الإصلاح (EN، التحية) – تنبيه: 4 رسائل لنفس الوكالة |
| 05 | SeekTeachers | ash@seekteachers.com | PASS بعد الإصلاح – تنبيه نفسه |
| 06 | SeekTeachers | zayd@seekteachers.com | PASS بعد الإصلاح – تنبيه نفسه |
| 07 | SeekTeachers | qr.supply@seekteachers.com | PASS بعد الإصلاح – تنبيه نفسه |
| 08 | SeekTeachers (الكويت) | jw@seekteachers.com | FAIL – مكرر 04، حُذف |
| 09 | SeekTeachers (الكويت) | zayd@seekteachers.com | FAIL – مكرر 06، حُذف |
| 10 | SeekTeachers (عُمان) | jw@seekteachers.com | FAIL – مكرر 04، حُذف |
| 11 | الهدف للتوظيف | targetjo@targetjo.com | PASS |
| 12 | الهدف للتوظيف | visa@targetjo.com | PASS – تنبيه: صندوق التأشيرات، رسالة ثانية لنفس الشركة |
| 13 | النخبة | info@eliteco-jo.com | PASS |
| 14 | النخبة | admin@eliteco-jo.com | PASS – تنبيه: رسالة ثانية لنفس الشركة |
| 15 | الصفصاف | info@safsaf.com.jo | PASS |
| 16 | المستقبل | info@futurejordan.com | PASS |
| 17 | المستقبل | futurejob33@gmail.com | PASS – تنبيه: gmail، رسالة ثانية لنفس الشركة |
| 18 | Edvectus (الإمارات) | leadership@edvectus.com | FAIL – صندوق وظائف القيادة المدرسية، وEdvectus مرسل لها في 26، حُذف |
| 19 | SeekTeachers (السعودية) | jw@seekteachers.com | FAIL – مكرر 04، حُذف |
| 20 | SeekTeachers (البحرين) | jw@seekteachers.com | FAIL – مكرر 04، حُذف |
| 21 | المهارات للتوظيف | skills_careers@yahoo.com | PASS (AR) – تنبيه: yahoo |
| 22 | الخبراء (TAG) | tagirecruit@tagi.com | PASS |
| 23 | قمة التميز | info@altamayoz-rec.com | PASS |
| 24 | قمة التميز | ceo@tamayoz-rec.com | PASS – تنبيه: نطاق مختلف عن 23، تأكد من الصحيح |
| 25 | منصة سجّل | info@mol.gov.jo | PASS – تنبيه: صندوق عام للوزارة، المنصة بالتسجيل الإلكتروني |
| 26 | Edvectus | teacher@edvectus.com | PASS بعد الإصلاح (EN) |
| 27 | Emirates International School – Jumeirah | laila@eischools.ae | PASS بعد الإصلاح: مدرسة IB ← EN + NoPhD + رسالة تقديم لمدرسة؛ تنبيه IELTS 7 |
| 28 | Teach Away / Edvectus (السعودية) | teacher@edvectus.com | FAIL – مكرر 26 والتحية لجهة غير صاحبة الإيميل، حُذف |
| 29 | Edvectus (الكويت) | teacher@edvectus.com | FAIL – مكرر 26، حُذف |
| 30 | وزارة العمل – دليل المكاتب | info@mol.gov.jo | FAIL – صف "مرجع" ومكرر 25، حُذف |

ملاحظة: فحص MX لم يُتح من هذه البيئة؛ `pipeline.py verify-emails --dir` يبقى لازماً قبل الإرسال. التنبيهات مكتوبة في حقل `warn` لكل رسالة.
