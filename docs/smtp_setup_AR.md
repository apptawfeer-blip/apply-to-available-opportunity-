# إعداد الإرسال عبر SMTP على جهازك

الإرسال من الإيميل **alsaydhamr77@gmail.com** يتم من جهازك لأن البيئة السحابية لا تسمح باتصال SMTP.

## كيف يعمل
1. Claude (كل ساعة في السحابة) يأخذ الرسائل التي ضغطتَ عليها "أضف لطابور الإرسال" في المكتب، ويضعها في `output/outbox/pending/` على GitHub.
2. جهازك (كل ساعة) يشغّل `smtp_sender.py send`: يسحب من GitHub، يرسل عبر Gmail بفاصل 2–5 دقائق، وينقل كل رسالة إلى `output/outbox/sent/` (أو `failed/`) ثم يرفع.
3. جهازك يشغّل أيضاً `smtp_sender.py inbox`: يقرأ الردود والارتدادات عبر IMAP ويضعها في `output/outbox/inbox/`.
4. Claude يقرأ النتائج ويحدّث المكتب والسجلات ويخبرك بأي رد.

لا يُرسل شيء لم تعتمده أنت في المكتب. إن كان جهازك مطفأً تبقى الرسائل في الانتظار وتُرسل عند تشغيله.

## الإعداد (مرة واحدة)
1. **فعّل التحقق بخطوتين** في حساب Google لـ alsaydhamr77@gmail.com، ثم أنشئ **كلمة مرور تطبيق** من myaccount.google.com/apppasswords (16 حرفاً).
2. **فعّل IMAP** في Gmail: الإعدادات ← إعادة التوجيه وPOP/IMAP ← تفعيل IMAP.
3. **استنسخ المستودع** على جهازك (يحتاج Python 3.9+ وGit وصلاحية الدفع إلى المستودع):
   ```bash
   git clone -b claude/nice-hypatia-mjjvo6 https://github.com/apptawfeer-blip/apply-to-available-opportunity-.git amer-agent
   ```
4. **احفظ بيانات الدخول** في ملف خارج المستودع `~/.amer_smtp.json` (لا يُرفع أبداً):
   ```json
   {"user": "alsaydhamr77@gmail.com", "password": "xxxx xxxx xxxx xxxx"}
   ```
5. **اختبر:**
   ```bash
   cd amer-agent && python3 scripts/smtp_sender.py test --to alsaydhamr77@gmail.com
   ```
   يجب أن ترى `SMTP OK` و`IMAP OK` وتصلك رسالة اختبار.

## التشغيل التلقائي كل ساعة
**Mac / Linux** (`crontab -e`)، الدقيقة 10 من كل ساعة (بعد تجهيز Claude في الدقيقة 58):
```
10 * * * * cd ~/amer-agent && /usr/bin/python3 scripts/smtp_sender.py send >> ~/amer_smtp.log 2>&1; /usr/bin/python3 scripts/smtp_sender.py inbox >> ~/amer_smtp.log 2>&1
```
على Mac يجب أن يكون الجهاز مستيقظاً (إعدادات البطارية ← منع السكون).

**Windows** (Task Scheduler): مهمة كل ساعة تشغّل
`python scripts\smtp_sender.py send` ثم `python scripts\smtp_sender.py inbox` مع "Start in" = مجلد المستودع.

## أوامر مفيدة
- `python3 scripts/smtp_sender.py send --dry-run` يعرض ما سيُرسل بلا إرسال.
- `python3 scripts/smtp_sender.py collect` يعرض المرسل والفاشل والوارد.
- إيقاف الإرسال: زر "إيقاف مؤقت" في المكتب (أو أوقف المهمة على جهازك).
