# -*- coding: utf-8 -*-
"""إرسال الإيميلات المعتمدة عبر SMTP من جهاز المستخدم (البيئة السحابية لا تسمح بـ SMTP).

التدفق:
  (السحابة، كل ساعة)  pipeline.py send-plan  ->  smtp_sender.py queue   -> output/outbox/pending/*.json  -> git push
  (جهاز المستخدم)     smtp_sender.py send    -> SMTP -> output/outbox/sent|failed/*.json             -> git push
  (جهاز المستخدم)     smtp_sender.py inbox   -> IMAP -> output/outbox/inbox/*.json (ردود + ارتدادات) -> git push
  (السحابة)           smtp_sender.py collect -> ما أُرسل/فشل/وصل ولم يُزامَن بعد مع المكتب
                      smtp_sender.py mark-synced --ids ...

بيانات الدخول على جهاز المستخدم فقط (لا تُرفع أبداً إلى GitHub):
  متغيرات البيئة SMTP_USER و SMTP_PASSWORD (كلمة مرور تطبيق Gmail من 16 حرفاً)،
  أو ملف ~/.amer_smtp.json  {"user": "...", "password": "..."}
اختياري: SMTP_HOST (smtp.gmail.com) SMTP_PORT (587) IMAP_HOST (imap.gmail.com) SMTP_FROM_NAME.

لا يرسل إلا ما وضعته السحابة في pending (رسائل approved بضغطة المستخدم في المكتب).
"""
import argparse, datetime, email.utils, glob, imaplib, json, mimetypes, os, random, re, smtplib, subprocess, sys, time
from email import policy
from email.message import EmailMessage
from email.parser import BytesParser
from zoneinfo import ZoneInfo

for _st in (sys.stdout, sys.stderr):  # Windows log redirection uses cp1252 and crashes on Arabic text
    try: _st.reconfigure(encoding="utf-8", errors="replace")
    except Exception: pass

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "outbox")
PENDING, SENT, FAILED, INBOX = (os.path.join(OUT, d) for d in ("pending", "sent", "failed", "inbox"))
try:
    TZ = ZoneInfo("Asia/Amman")
except Exception:  # Windows Python has no tz database unless the tzdata package is installed; Jordan is UTC+3 all year
    TZ = datetime.timezone(datetime.timedelta(hours=3), "Asia/Amman")
# Gmail / SMTP replies that mean "stop sending for now" (daily limit, suspicious activity, auth)
STOP_RE = re.compile(r"5\.4\.5|4\.7\.0|limit|suspicious|rate|too many|temporar|try again later", re.I)


def now():
    return datetime.datetime.now(TZ).strftime("%Y-%m-%d %H:%M")


def jload(p):
    return json.load(open(p, encoding="utf-8-sig"))  # utf-8-sig: PowerShell 5 writes a BOM


def jdump(obj, p):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump(obj, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def git(*args, check=True):
    r = subprocess.run(["git", "-c", "safe.directory=*", "-C", ROOT, *args], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        print(f"git {' '.join(args)} failed ({r.returncode}): {(r.stderr or r.stdout).strip()[:400]}", file=sys.stderr)
        if check: raise RuntimeError("git failed: " + " ".join(args))
    return r


def git_sync(msg):
    """commit output/outbox and push, pulling (rebase) when the remote moved meanwhile; never crashes the run"""
    try:
        _git_sync(msg)
    except Exception as e:
        print("git sync skipped:", e, file=sys.stderr)


def _git_sync(msg):
    git("add", "-A", "output/outbox")
    if git("diff", "--cached", "--quiet", check=False).returncode == 0:
        return
    git("commit", "-m", msg)
    br = git("rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
    for i in range(4):
        if git("push", "-u", "origin", br, check=False).returncode == 0:
            return
        git("pull", "--rebase", "origin", br, check=False)
        time.sleep(2 ** i * 2)
    print("تحذير: تعذر الرفع إلى GitHub، سيُعاد في التشغيل القادم", file=sys.stderr)


def creds():
    u, p = os.environ.get("SMTP_USER"), os.environ.get("SMTP_PASSWORD")
    f = os.path.expanduser("~/.amer_smtp.json")
    if (not u or not p) and os.path.exists(f):
        c = jload(f); u, p = u or c.get("user"), p or c.get("password")
    if not u or not p:
        sys.exit("بيانات الدخول ناقصة: ضع SMTP_USER و SMTP_PASSWORD أو ملف ~/.amer_smtp.json")
    return u, p.replace(" ", "")


def _cfg_port():
    f = os.path.expanduser("~/.amer_smtp.json")
    try: return int(jload(f).get("port") or 0) if os.path.exists(f) else 0
    except Exception: return 0


def smtp_login():
    u, p = creds()
    host = os.environ.get("SMTP_HOST", "smtp.gmail.com"); port = int(os.environ.get("SMTP_PORT") or _cfg_port() or 587)
    if port == 465:   # implicit TLS: works where port 587 is blocked or intercepted (antivirus, ISP)
        s = smtplib.SMTP_SSL(host, 465, timeout=60)
    else:
        s = smtplib.SMTP(host, port, timeout=60); s.starttls()
    s.login(u, p)
    return s, u


def rel(path):
    """repo-relative path from an absolute cloud path or a 'sha256:<hex>:<path>' attachment reference"""
    m = re.match(r"sha256:[0-9a-f]{64}:(.+)$", path)
    if m: path = m.group(1)
    path = path.replace("\\", "/")
    i = path.find("/cv/")
    return path[i + 1:] if i >= 0 else path


# ---------------------------------------------------------------- cloud side
def queue(a):
    """plan.json (from pipeline.py send-plan) -> one pending file per message"""
    plan = jload(a.plan); n = 0
    for it in plan.get("items", []):
        did = it["doc_id"]
        if any(os.path.exists(os.path.join(d, did + ".json")) for d in (PENDING, SENT)):
            continue
        jdump({"doc_id": did, "to": it["to"], "subject": it["subject"], "htmlBody": it["htmlBody"], "body": it["body"],
               "attachments": [{"path": rel(x["content"]), "filename": x["filename"]} for x in it.get("attachments", [])],
               "name": it.get("name", ""), "country": it.get("country", ""), "queued_at": now(),
               "gap_minutes": plan.get("gap_minutes", [2, 5])}, os.path.join(PENDING, did + ".json"))
        n += 1; print("QUEUED", did, it["to"])
    print(json.dumps({"queued": n, "pending_total": len(glob.glob(os.path.join(PENDING, "*.json")))}, ensure_ascii=False))


def collect(a):
    """sent / failed / inbox records the desk has not been told about yet"""
    res = {}
    for k, d in (("sent", SENT), ("failed", FAILED), ("inbox", INBOX)):
        res[k] = [r for r in (jload(f) for f in sorted(glob.glob(os.path.join(d, "*.json")))) if not r.get("synced")]
    res["pending"] = [os.path.basename(f)[:-5] for f in glob.glob(os.path.join(PENDING, "*.json"))]
    print(json.dumps(res, ensure_ascii=False, indent=1))


def mark_synced(a):
    ids = set(a.ids); n = 0
    for d in (SENT, FAILED, INBOX):
        for f in glob.glob(os.path.join(d, "*.json")):
            if os.path.basename(f)[:-5] in ids:
                r = jload(f); r["synced"] = now(); jdump(r, f); n += 1
    print("synced", n)


# ---------------------------------------------------------------- user's machine
def build_msg(it, sender):
    m = EmailMessage(policy=policy.SMTP)
    m["From"] = email.utils.formataddr((os.environ.get("SMTP_FROM_NAME", "Amer AlSaaideh"), sender))
    m["To"] = it["to"]; m["Subject"] = it["subject"]
    m["Date"] = email.utils.formatdate(localtime=True)
    m["Message-ID"] = email.utils.make_msgid(domain=sender.split("@")[-1])
    m.set_content(it["body"]); m.add_alternative(it["htmlBody"], subtype="html")
    for x in it.get("attachments", []):
        p = os.path.join(ROOT, x["path"])
        with open(p, "rb") as fh:
            mt = (mimetypes.guess_type(x["filename"])[0] or mimetypes.guess_type(p)[0] or "application/octet-stream").split("/")
            m.add_attachment(fh.read(), maintype=mt[0], subtype=mt[1], filename=x["filename"])
    return m


def send(a):
    if not a.no_git: git("pull", "--rebase", "--autostash", check=False)
    files = sorted(glob.glob(os.path.join(PENDING, "*.json")), key=lambda f: jload(f).get("queued_at", ""))
    if not files:
        print("لا شيء للإرسال"); return
    if a.dry_run:
        for f in files:
            it = jload(f); print("DRY", it["to"], "|", it["subject"], "|", [x["filename"] for x in it["attachments"]])
        return
    s, sender = smtp_login(); sent = 0
    try:
        for i, f in enumerate(files):
            it = jload(f); did = it["doc_id"]
            if os.path.exists(os.path.join(SENT, did + ".json")):
                os.remove(f); continue
            if i and not a.no_wait:
                g = it.get("gap_minutes", [2, 5]); time.sleep(random.uniform(g[0], g[1]) * 60)
            try:
                m = build_msg(it, sender)
                try:
                    s.send_message(m)
                except smtplib.SMTPServerDisconnected:   # idle connection dropped during the gap: reconnect once
                    s, sender = smtp_login(); s.send_message(m)
                rec = {k: it[k] for k in ("doc_id", "to", "subject", "name", "country", "queued_at")}
                rec.update(sent_at=now(), message_id=m["Message-ID"], from_addr=sender)
                jdump(rec, os.path.join(SENT, did + ".json")); os.remove(f); sent += 1
                print("SENT", did, it["to"])
            except Exception as e:
                err = f"{type(e).__name__}: {e}"
                if STOP_RE.search(err):
                    print("توقف: خطأ حد إرسال/نشاط مشبوه من الخادم، تبقى الرسائل في pending:", err, file=sys.stderr)
                    jdump({"doc_id": did, "to": it["to"], "error": err, "at": now(), "kind": "limit", "kept_pending": True},
                          os.path.join(FAILED, f"limit_{datetime.datetime.now(TZ):%Y%m%d%H%M}.json"))
                    break
                jdump({"doc_id": did, "to": it["to"], "subject": it["subject"], "name": it.get("name", ""), "error": err, "at": now()},
                      os.path.join(FAILED, did + ".json")); os.remove(f)
                print("FAILED", did, err, file=sys.stderr)
    finally:
        try: s.quit()
        except Exception: pass
    if not a.no_git: git_sync(f"smtp: أُرسل {sent} – {now()}")


def _text(msg):
    part = msg.get_body(preferencelist=("plain", "html"))
    t = part.get_content() if part else ""
    if part is not None and part.get_content_type() == "text/html":
        t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", t).strip()[:3000]


def inbox(a):
    """bounces and replies from organizations we emailed (last N days), via IMAP"""
    if not a.no_git: git("pull", "--rebase", "--autostash", check=False)
    u, p = creds()
    sent_to = {jload(f)["to"].lower() for f in glob.glob(os.path.join(SENT, "*.json"))}
    FREE = {"gmail.com", "googlemail.com", "yahoo.com", "hotmail.com", "outlook.com", "live.com", "icloud.com", "aol.com", "msn.com", "yahoo.co.uk"}
    domains = {t.split("@")[-1] for t in sent_to} - FREE   # never match replies by a free-mail domain
    im = imaplib.IMAP4_SSL(os.environ.get("IMAP_HOST", "imap.gmail.com")); im.login(u, p)
    since = (datetime.date.today() - datetime.timedelta(days=a.days)).strftime("%d-%b-%Y")
    # Inbox + Spam (Gmail's spam folder carries the \Junk flag; its display name can be localized)
    spam = "[Gmail]/Spam"
    try:
        for line in im.list()[1] or []:
            s = line.decode(errors="ignore")
            if "\\Junk" in s:
                spam = s.rsplit(' "/" ', 1)[-1].strip().strip('"'); break
    except Exception:
        pass
    n = 0
    for folder, prefix in (("INBOX", ""), (spam, "spam-")):
        try:
            typ, _ = im.select(f'"{folder}"' if " " in folder else folder, readonly=True)
            if typ != "OK": continue
        except Exception:
            continue
        _, data = im.uid("search", None, "SINCE", since)
        n += _scan(im, data, prefix, u, sent_to, domains)
    im.logout()
    if not a.no_git: git_sync(f"smtp: صندوق الوارد {n} جديد – {now()}")


def _scan(im, data, prefix, u, sent_to, domains):
    n = 0
    for uid in data[0].split():
        fn = os.path.join(INBOX, prefix + uid.decode() + ".json")
        if os.path.exists(fn): continue
        _, raw = im.uid("fetch", uid, "(BODY.PEEK[])")
        msg = BytesParser(policy=policy.default).parsebytes(raw[0][1])
        frm = email.utils.parseaddr(str(msg.get("From", "")))[1].lower(); subj = str(msg.get("Subject", ""))
        bounce = bool(re.match(r"(mailer-daemon|postmaster)@", frm)) or re.search(r"undeliver|delivery status|failure notice", subj, re.I)
        if frm == u.lower() or (not bounce and frm not in sent_to and frm.split("@")[-1] not in domains):
            continue
        jdump({"uid": prefix + uid.decode(), "kind": "bounce" if bounce else "reply", "from": frm, "date": str(msg.get("Date", "")),
               "subject": subj, "message_id": str(msg.get("Message-ID", "")), "in_reply_to": str(msg.get("In-Reply-To", "")),
               "folder": "spam" if prefix else "inbox", "text": _text(msg)}, fn); n += 1
        print("SPAM" if prefix else "INBOX", "bounce" if bounce else "reply", frm, subj[:60])
    return n


def test(a):
    s, sender = smtp_login(); print("SMTP OK:", sender)
    if a.to:
        it = {"to": a.to, "subject": "اختبار الإرسال – SMTP test", "body": "رسالة اختبار.", "htmlBody": "<p>رسالة اختبار.</p>", "attachments": []}
        s.send_message(build_msg(it, sender)); print("أُرسلت رسالة اختبار إلى", a.to)
    s.quit()
    u, p = creds(); im = imaplib.IMAP4_SSL(os.environ.get("IMAP_HOST", "imap.gmail.com")); im.login(u, p); im.logout(); print("IMAP OK")


def main():
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest="cmd", required=True)
    x = sp.add_parser("queue"); x.add_argument("--plan", default=os.path.join(ROOT, "output", "desk", "outbox", "plan.json"))
    sp.add_parser("collect")
    x = sp.add_parser("mark-synced"); x.add_argument("--ids", nargs="+", required=True)
    x = sp.add_parser("send"); x.add_argument("--dry-run", action="store_true"); x.add_argument("--no-wait", action="store_true"); x.add_argument("--no-git", action="store_true")
    x = sp.add_parser("inbox"); x.add_argument("--days", type=int, default=3); x.add_argument("--no-git", action="store_true")
    x = sp.add_parser("test"); x.add_argument("--to")
    a = ap.parse_args()
    {"queue": queue, "collect": collect, "mark-synced": mark_synced, "send": send, "inbox": inbox, "test": test}[a.cmd](a)


if __name__ == "__main__":
    main()
