# مراجعة مستقلة – 2026-11-29_1730_newsources

المراجع لم يشارك في الكتابة. المراجع: CLAUDE.md (القواعد الذهبية، الأقسام 3 و4، أسلوب عامر)، قائمة المراجع في `.claude/skills/taqdeem/SKILL.md`، `scripts/cv_content.py`، `gulf.json`.

## off-01 – English Today Recruitment (hr@englishrecruitment.com): **PASS**
- `log_tool.py check` بالإيميل والاسم: لا تطابق. لا ذكر لها في أي ملف آخر في output/config.
- الادعاءات كلها في السيرة: ماجستير امتياز، خبرة 5+ سنوات، الدمج وغرف المصادر وIEP وتدريب المعلمين، "worked in Qatar" (بلا مدة)، محاضر في جامعة اليرموك.
- مكتب توظيف → Full CV: الإنجليزية `/_blob/21e90d0a0f0c1eef85eecf8f67e60d4e` أساسية، والعربية `/_blob/41d5745ccdf8bd83f10596c1b0d7a42f` إضافية. أسماء المرفقات نظيفة (`Amer_AlSaaideh_CV_English.pdf` / `Arabic.pdf`).
- الإنجليزية مناسبة لوكالة إقليمية للمعلمين الوافدين، و`body_ar` ترجمة أمينة.
- سطر الوظيفة (special education, inclusion or learning support في الخليج أو الأردن) يناسب الوكالة (إعلاناتها تشمل Special Needs Teacher).
- الأسلوب: يبدأ بمن هو، "Amer Abdeljalil"، بلا مجاملة، 4 أسطر، لا توقيع في النص، لا شرطات طويلة. body_orig = body.
- الإيميل يظهر في إعلانات الوكالة نفسها على عدة مواقع ونطاقه نطاقها؛ غير مؤكد من الموقع ولا MX، وهذا مذكور في `warn` و`verify: risky`. شرط المتحدث الأصلي في كثير من الإعلانات لا كلها (بعضها Non-Native)، فلا تقتصر على الجوازات الغربية. طلب الصورة مذكور في warn (لم تُرفق، صحيح).

## off-02 – Royal Maison (recruitment@royal-maison.com): **PASS**
- `log_tool.py check`: لا تطابق.
- الادعاءات نفسها وكلها في السيرة.
- Full CV بالمرفقين الصحيحين وأسماء نظيفة؛ الإنجليزية مناسبة لوكالة في دبي، و`body_ar` أمينة.
- سطر الوظيفة (shadow teacher or learning support roles in Dubai) يطابق خدمتها وإعلانها (Learning Support Tutor). أنها تعمل مع العائلات لا المدارس مذكور في warn.
- الأسلوب سليم، 4 أسطر، بلا توقيع أو شرطات طويلة. body_orig = body.
- الإيميل بنطاق الوكالة ومن إعلانها على موقع وسيط؛ غير مؤكد ومُعلَّم `verify: risky`. لا دليل على قيود جنسية.

لا تعديلات أُجريت على ملفات JSON.
