# تقسيم النظام إلى وكلاء (Multi-agent)

النظام الحالي مبني أصلاً كمراحل مستقلة؛ كل مرحلة تقرأ ملفاً وتكتب ملفاً في `output/runs/<stamp>_<channel>/`، فيسهل فصلها إلى وكلاء.

## الوكلاء الرئيسيون (كل واحد مهمة/جلسة)
| الوكيل | متى | المدخل ← المخرج | الأدوات |
|---|---|---|---|
| **Orchestrator** (تقديم ايميل N) | بطلب المستخدم / صباحاً | يوزّع على الوكلاء الفرعيين أدناه | Agent |
| **Sender** | كل ساعة | طابور المكتب ← `send-plan` ← Gmail ← `sync-desk` | ArtifactData, Gmail send, pipeline |
| **Replies watcher** | كل ساعة (أو ضمن Sender) | `reply-query` ← Gmail ← `replies-export` ← collection `replies` | Gmail read, ArtifactData |
| **Researcher** (تقديم بحث [دولة]) | بطلب | مصادر علنية ← JSON ← `targets_tool import` | WebSearch/Fetch, scripts/research |
| **Status** | صباحاً | sync-sent/bounces/replies ← stats ← اللوحة | Gmail read, Artifact |

## الوكلاء الفرعيون لخط "تقديم ايميل" (بالترتيب)
| # | الوكيل الفرعي | ينفّذ | يكتب |
|---|---|---|---|
| 0 | Precheck | `quota`، `ramp`، `verify-emails --dir` للمعتمد، تراكم المكتب | `precheck.json` |
| 1 | Selector | `pipeline.py select --channel email --count N` + `log_tool check` + استبعاد غير ذي الصلة | `selection.json` |
| 2 | Researcher | لكل جهة: معلومة حقيقية + نبذة + careers_url + vacancy + فحص MX | `research.json` |
| 3 | Writer | نص لكل جهة بالقالب + الأسلوب + humanizer | `texts.json` |
| 4 | Builder | `desk-export --run` ← ArtifactData batch (status `ready`) | `desk_export/` |
| R | Reviewer (مستقل، لم يشارك) | قائمة الفحص في SKILL.md لكل رسالة | `review.md` (PASS/FAIL) |

- شغّل 2 و3 بالتوازي لكل مجموعة جهات (مثلاً 5 وكلاء × 6 جهات).
- لا تُعلَّم المهمة مكتملة إلا بـ PASS من Reviewer؛ FAIL ← يعود للـ Writer.
- التفاصيل الدقيقة لكل مرحلة في `.claude/skills/taqdeem/SKILL.md` (أقسام Helper-0..4 و Reviewer).

## قواعد الأمان (ضعها في كل وكيل)
- الإرسال فقط لما حالته `approved` بضغطة المستخدم؛ لا وكيل يضع `approved`.
- لا reply/forward (ممنوعة في settings.json).
- الحد اليومي من `ramp` ولا يُتجاوز؛ لا إيقاف تلقائي، الإيقاف بزر المستخدم.
- الواتساب: `pending_approval` ← `ready` فقط بموافقة المستخدم.
- كل كتابة على المكتب بـ `if_version`.
- فشل أي خطوة ← `issues_tool.py add`.
- وكيل واحد فقط يرسل في نفس الوقت (Sender)، لتجنب التكرار وتجاوز الحد.
