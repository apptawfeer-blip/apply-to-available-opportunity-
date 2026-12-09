# مراجعة مستقلة – 2026-12-09_1105_jobs

المراجع لم يشارك في البحث أو الكتابة. المراجع عليه: CLAUDE.md (الأقسام 1، 2، 3، 4، 4ب، 6ب)، `scripts/cv_content.py`، قسم "أسلوب عامر" في SKILL.md، و`new.json` و`found_*.json` و`filtered.md`.

## الفلترة والتكرار
- `filtered.md`: حذف dedup 5 مكررات. أُبقيت 3 وظائف (الصحراء، Regent LSA، GEMS Al Barsha LSA). Regent LSA مسمى مختلف عن Secondary Inclusion Teacher المقدَّم عليه 29/11، فلا تكرار. الاستبعادات (Abu Dhabi University تتطلب دكتوراه مكتملة وBCBA، SeekTeachers، King Faisal للإناث) مبررة.
- `log_tool.py check` على cv@asrs.ae / Al Sahraa وعلى qawjobs@qf.org.qa / Qatar Academy Al Wakra: لا تطابق.

## 1) queue / job-2026-12-09-1105-jobs-01 – Al Sahraa Group (أبوظبي، بني ياس)
- الإيميل cv@asrs.ae وارد في الإعلان (new.json: "as stated in the posting"). المسمى كما في الإعلان.
- اللغة إنجليزية (لغة الإعلان، جهة توظيف لمدرسة في الإمارات). سيرة NoPhD الإنجليزية `/_blob/3a7cabf…` واسم المرفق `Amer_AlSaaideh_CV_English.pdf` بلا _S. لا جواز ولا هوية ولا صورة.
- كل الوقائع من cv_content.py: خبرة +5 سنوات منسق دمج ومعلم غرفة مصادر، العمل في قطر ضمن فريق متعدد التخصصات (صيغة عامة بلا مدة)، IEP بعد اختبارات رسمية وغير رسمية، الدمج الكلي لأول مرة، تدريب المعلمين، العربية لغة أم. لا ادعاء CACHE أو RBT. لا دكتوراه.
- القيود موضحة في about_facts وwarn: الجنسية العربية (متحققة)، العمر 25–45 (غير مذكور في السيرة)، الراتب 3,000 درهم، MX غير مفحوص.
- status: ready، priority: true. لا شرطات طويلة. لا مجاملة عن الجهة. الترجمة العربية أمينة.
- **إصلاح:** "a BA and an MA in Special Education (Excellent)" توحي بأن البكالوريوس بتقدير امتياز، والسيرة تقول "جيد جداً". عُدّلت إلى "a BA in Special Education and an MA in Special Education (Excellent)" في النص وفي الترجمة العربية، وحُدّث body_orig ليطابق.

## 2) queue / off-2026-12-09-1105-jobs-01 – Qatar Academy Al Wakra (مؤسسة قطر)
- مدرسة دولية من مؤسسة قطر ← إنجليزي + NoPhD: السيرة الإنجليزية `/_blob/3a7cabf…` والعربية الإضافية `/_blob/060c7d6…` (كلاهما NoPhD)، والأسماء الظاهرة بلا _S. لا دكتوراه في النص.
- الإيميل مصدره صفحة فريق المدرسة (qaw.edu.qa/community/our-team) بحسب بحث 29/11؛ MX لم يُفحص من السحابة، وهذا مذكور في warn. تنبيه التقديم السابق لـ Qatar Academy Al Khor (مدرسة مختلفة) موجود.
- الوقائع كلها من السيرة. "Shadow teacher" ضمن الوظائف المقترحة في CLAUDE.md للمدارس. status: ready، priority: false (رسالة مكتب لا وظيفة، صحيح).
- **إصلاحات:** نفس تصحيح تقدير البكالوريوس؛ أُضيفت نبذة `about` (كانت فارغة) و`about_url` والمدينة "Al Wakra" من بيانات البحث نفسها؛ حُدّث body_orig.

## 3) careers / job-2026-12-09-1105-jobs-02 – Regent International School (LinkedIn)
- المسمى ورابط LinkedIn مطابقان لـ new.json. إنجليزي، سيرة NoPhD الإنجليزية، الاسم الظاهر نظيف.
- الوقائع من السيرة (ومنها خفض التحاق غرفة المصادر 10% 2018–2022، والفئات: صعوبات تعلم، توحد، إعاقة ذهنية). لا وعود بشهادة شرطة أو مراجع.
- **إصلاحات:** تصحيح تقدير البكالوريوس؛ صياغة المسمى في الجملة صارت "Inclusion Learning Support Assistant position (January 2027 start) at Regent International School" بدل تكرار اسم المدرسة داخل المسمى؛ الإعلان يطلب إثبات المؤهلات فأُضيفت شهادة الماجستير من assets.json إلى documents_ready/documents_urls. المراجع وشهادة الشرطة غير متوفرة، وتبقى ظاهرة في documents ليعرف المستخدم.

## 4) careers / job-2026-12-09-1105-jobs-03 – GEMS Al Barsha National School (LinkedIn)
- المسمى والرابط مطابقان. إنجليزي، NoPhD، الاسم نظيف. الإعلان نُشر 11/11 (أقدم من النافذة لكنه ما زال مفتوحاً، مذكور في البيانات).
- الوقائع من السيرة: تدريب تعديل السلوك في المبتكرون، ودورة مهارات وفنيات تعديل السلوك في عمّان الأهلية، العربية لغة أم.
- **إصلاح:** تصحيح تقدير البكالوريوس.

## ملاحظات للوكيل الرئيسي
- `export/_index.json` يذكر وثيقة المكتب off-01 فقط ومساره `output/desk/export/...`. الملفات المعدّلة هنا هي نسخ `output/runs/2026-12-09_1105_jobs/export/`، فيجب رفعها هي (الأربع) أو نسخها فوق `output/desk/export` قبل `ArtifactData batch`.
- الطول: رسائل الوظيفة أطول قليلاً من 4–6 أسطر بسبب النقاط الثلاث، وهذا مقبول لرسائل الوظائف المعلنة.

RESULT: PASS
