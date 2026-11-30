# -*- coding: utf-8 -*-
"""الوظائف الشاغرة + مكاتب التوظيف (مهارة "الوظائف المتاحة"، .claude/skills/wazaif/SKILL.md).

  sites          --run DIR                 -> sites_{1..4}.json (3 مجموعات مواقع + التواصل الاجتماعي) مع الكلمات المفتاحية
  dedup          --run DIR [--desk DIR]    -> found_*.json -> new.json (بلا تكرار) + jobs_seen.json + فحص تغطية الكلمات
  export         --run DIR [--desk DIR]    -> texts.json -> output/desk/export/ (queue لوظائف الإيميل، careers للموقع/LinkedIn/تطبيق/واتساب)
  offices        --run DIR --count N [--desk DIR] -> offices_selection.json (الأهمية أولاً، مؤكدة فقط، إعادة بعد 6 أشهر)
  office-export  --run DIR [--desk DIR]    -> رسائل المكاتب (texts من الكاتب، أو القالب) -> output/desk/export/
  mark-offices   --desk DIR                -> يسجّل المكاتب المرسلة في output/jobs/offices_log.json
  dash-export                              -> output/dashboard/*.json -> output/desk/export/dash_*.json (مستندات dash/* في المكتب)
"""
import argparse, subprocess, datetime, glob, json, os, re, sys, unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pipeline as P  # noqa: E402
import drafts_tool as D  # noqa: E402
from openpyxl import load_workbook  # noqa: E402

ROOT = P.ROOT
JOBS = os.path.join(ROOT, "output", "jobs")
SEEN = os.path.join(JOBS, "jobs_seen.json")
OFFLOG = os.path.join(JOBS, "offices_log.json")
DESK = os.path.join(ROOT, "output", "desk")
EXP = os.path.join(DESK, "export")
KW = json.load(open(os.path.join(ROOT, "config", "job_keywords.json"), encoding="utf-8"))
OFF_POLICY = P.POLICY.get("offices", {"resend_after_days": 182})
AR2EN = {"الأردن": "Jordan", "قطر": "Qatar", "السعودية": "Saudi", "الإمارات": "UAE", "الكويت": "Kuwait", "عُمان": "Oman", "عمان": "Oman",
         "البحرين": "Bahrain", "دولي (كل الخليج)": "International"}
IMPORTANCE = {"عالية جداً": 0, "عالية": 1, "متوسطة-عالية": 2, "متوسطة": 3, "منخفضة-متوسطة": 4, "منخفضة": 5}
METHODS = ("email", "website", "linkedin", "app", "whatsapp")


def jl(p, default=None):
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else default


def jd(o, p):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump(o, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def norm(s):
    s = unicodedata.normalize("NFKC", str(s or "")).lower()
    s = re.sub(r"[أإآ]", "ا", s); s = s.replace("ة", "ه").replace("ى", "ي")
    s = re.sub(r"\b(the|school|international|llc|l\.l\.c|co|company|wll|w\.l\.l|group)\b", " ", s)
    return re.sub(r"[^\w]+", " ", s).strip()


def norm_url(u):
    u = str(u or "").strip().lower()
    u = re.sub(r"^https?://(www\.|m\.|web\.)?", "", u); u = re.sub(r"[?#].*$", "", u)
    return u.rstrip("/")


GENERIC = {"the", "school", "schools", "international", "education", "group", "recruiter", "for", "an", "a", "private", "client", "academy"}
LI_ID = re.compile(r"(?:/view/(?:[^/?#]*-)?|li-|currentJobId=)(\d{9,})")


def _org_head(org):
    for w in norm(org).split():
        if w not in GENERIC and len(w) > 2:
            return w
    return ""


def job_keys(j):
    ks = set()
    # same ad on Bayt/LinkedIn/aggregators: LinkedIn job id, and title + country + first distinctive word of the org
    m = LI_ID.search(str(j.get("url") or "") + " " + str(j.get("source_site") or ""))
    if m: ks.add("li:" + m.group(1))
    if j.get("title"): ks.add("t2:" + norm(j["title"]) + "|" + str(j.get("country", "")).lower() + "|" + _org_head(j.get("org", "")))
    if j.get("org") and j.get("title"): ks.add("t:" + norm(j["org"]) + "|" + norm(j["title"]) + "|" + str(j.get("country", "")).lower())
    if j.get("url"): ks.add("u:" + norm_url(j["url"]))
    if j.get("apply_email"): ks.add("e:" + str(j["apply_email"]).strip().lower() + "|" + norm(j.get("title", "")))
    return ks


def desk_docs(d, coll):
    out = []
    for f in glob.glob(os.path.join(d or "", coll, "*.json")) if d else []:
        x = jl(f); x = x.get("data", x); x["_id"] = os.path.basename(f)[:-5]; out.append(x)
    return out


def max_n(d):
    return max([int(x.get("n") or 0) for x in desk_docs(d, "queue")] + [0])


# ---------------------------------------------------------------- search groups
def sites(a):
    wb = load_workbook(os.path.join(JOBS, "job_sites.xlsx"), data_only=True); ws = wb.worksheets[0]
    rows = [{"name": r[2], "category": r[1], "url": r[3], "status": r[5], "account_email": r[4]}
            for r in ws.iter_rows(min_row=2, values_only=True) if r[2]]
    # public search pages any agent can open without login (more come from the agent's own WebSearch)
    extra = [{"name": "LinkedIn Jobs (public search)", "category": "مواقع التوظيف", "url": "https://www.linkedin.com/jobs/search/?keywords=special%20education&location=Qatar"},
             {"name": "Bayt search", "category": "مواقع التوظيف", "url": "https://www.bayt.com/en/international/jobs/special-education-jobs/"},
             {"name": "Indeed Gulf (qa/ae/sa/kw/om/bh/jo)", "category": "مواقع التوظيف", "url": "https://qa.indeed.com/jobs?q=special+education"},
             {"name": "Google Jobs via WebSearch", "category": "بحث عام", "url": ""}]
    allsites = rows + extra
    groups = [allsites[0::3], allsites[1::3], allsites[2::3]]
    common = {"keywords": KW, "recency_days": KW.get("recency_days", 14), "fit_profile": "scripts/cv_content.py",
              "output": "found_N.json + coverage_N.json (see .claude/skills/wazaif/SKILL.md)"}
    os.makedirs(a.run, exist_ok=True)
    for i, g in enumerate(groups, 1):
        jd(dict(common, agent=i, kind="job_sites", sites=g), os.path.join(a.run, f"sites_{i}.json"))
    jd(dict(common, agent=4, kind="social", sites=[{"name": s, "url": "https://" + s} for s in KW["social"]["sites"]],
            hints=KW["social"]["hints_ar"]), os.path.join(a.run, "sites_4.json"))
    print(json.dumps({"run": a.run, "groups": [len(g) for g in groups] + [len(KW["social"]["sites"])]}, ensure_ascii=False))


# ---------------------------------------------------------------- dedup
def all_keywords():
    return KW["titles_en"] + KW["titles_ar"] + KW["skills"] + KW["ready_searches"]


def dedup(a):
    found = []
    # Chrome search on the user's computer (logged-in sites) drops its results in output/jobs/chrome_inbox/<YYYY-MM-DD>.json
    # before 11:00; files not yet merged are copied into this run as found_chrome_<date>.json, then moved to chrome_inbox/done/
    inbox = os.path.join(JOBS, "chrome_inbox")
    for f in sorted(glob.glob(os.path.join(inbox, "*.json"))):
        dst = os.path.join(a.run, "found_chrome_" + os.path.basename(f))
        if not os.path.exists(dst):
            jd(jl(f, []), dst)
        if not a.dry_run:
            os.makedirs(os.path.join(inbox, "done"), exist_ok=True); os.replace(f, os.path.join(inbox, "done", os.path.basename(f)))
    for f in sorted(glob.glob(os.path.join(a.run, "found_*.json"))):
        for j in jl(f, []) or []:
            if isinstance(j, dict) and j.get("title") and (j.get("url") or j.get("apply_email")):
                j["_agent"] = os.path.basename(f)[6:-5]; found.append(j)
    # coverage: every keyword must have been searched by at least one agent
    used = set()
    for f in glob.glob(os.path.join(a.run, "coverage_*.json")):
        for k in jl(f, []) or []: used.add(str(k).strip().lower())
    missing = [k for k in all_keywords() if k.strip().lower() not in used]
    seen = jl(SEEN, {"keys": {}, "jobs": []})
    known = set(seen["keys"])
    for old_job in seen.get("jobs", []):   # earlier runs stored only the original key types: rebuild the newer ones too
        known |= job_keys(old_job)
    for e in P.load_ledger():
        if e.get("email"): known.add("e:" + str(e["email"]).strip().lower() + "|")
    for x in desk_docs(a.desk, "queue") + desk_docs(a.desk, "careers"):
        known |= job_keys({"org": x.get("name"), "title": x.get("title") or x.get("vacancy_title"), "country": x.get("country"),
                           "url": x.get("job_url") or (x.get("url") if x.get("priority") else ""), "apply_email": x.get("to") if x.get("job") else ""})
    new, dup, today = [], [], P.today().isoformat()
    for j in found:
        ks = job_keys(j)
        # same email already contacted at all (any title) counts as a duplicate org contact
        em = str(j.get("apply_email") or "").strip().lower()
        if ks & known or (em and "e:" + em + "|" in known):
            dup.append({"title": j["title"], "org": j.get("org"), "agent": j["_agent"]}); continue
        j["method"] = j.get("apply_method") if j.get("apply_method") in METHODS else ("email" if em else "website")
        j["id"] = len(new) + 1; new.append(j); known |= ks
        for k in ks: seen["keys"][k] = today
        seen["jobs"].append({"date": today, "title": j["title"], "org": j.get("org"), "country": j.get("country"), "url": j.get("url"), "method": j["method"]})
    jd(new, os.path.join(a.run, "new.json"))
    if not a.dry_run: jd(seen, SEEN)
    print(json.dumps({"found": len(found), "new": len(new), "duplicates": len(dup), "by_method": {m: sum(1 for j in new if j["method"] == m) for m in METHODS},
                      "keywords_not_searched": missing}, ensure_ascii=False))


# ---------------------------------------------------------------- desk export
def _assets():
    return jl(os.path.join(DESK, "assets.json"))


def _docs_for(keys):
    A = _assets(); urls, names = [], []
    for k in keys or []:
        for kk in A.get("doc_groups", {}).get(k, [k]):
            d = A["docs"].get(kk)
            if d and d["url"] not in urls: urls.append(d["url"]); names.append(d["send_name"])
    return urls, names


def _cv(lang, cv):
    A = _assets(); f = D.CV[(lang, cv)]
    return A["cv"][f], D.SEND_NAME[lang]


def _queue_doc(n, run, t, lang, cv, kind, priority, extra_urls=(), extra_names=()):
    sh, sl = D.sig_block({"lang": lang, "country": t.get("country")})
    cv_url, send_name = _cv(lang, cv)
    return {"n": n, "run": run, "country": t.get("country") or "", "row": None, "name": t.get("org") or t.get("name") or "",
            "type": kind, "city": t.get("city") or "", "website": t.get("website") or "", "to": t["to"], "subject": t["subject"],
            "lang": lang, "cv": cv, "body": t["body"], "body_orig": t["body"], "subject_orig": t["subject"],
            "sig_html": sh, "sig_text": sl[0] + "\n" + "\n".join(sl[1:]), "cv_url": cv_url, "send_name": send_name,
            "extra_cv_urls": list(extra_urls), "extra_send_names": list(extra_names),
            "status": "ready", "sent_at": "", "edited": False, "priority": priority,
            "about": t.get("about", ""), "about_facts": t.get("facts", []), "about_url": t.get("url") or t.get("about_url") or "",
            "warn": t.get("warn", ""), "careers_url": t.get("careers_url", ""), "job": kind == "وظيفة معلنة",
            "title": t.get("title", ""), "job_url": t.get("url", ""), "deadline": t.get("deadline", ""),
            "vacancy": (t.get("title", "") + (" – " + t["url"] if t.get("url") else "")) if kind == "وظيفة معلنة" else "",
            "subject_ar": t.get("subject_ar", ""), "body_ar": t.get("body_ar", "")}


def _write_export(rows, tag):
    os.makedirs(EXP, exist_ok=True)
    for f in glob.glob(os.path.join(EXP, "*.json")): os.remove(f)
    idx = []
    for coll, did, data in rows:
        f = os.path.join(EXP, f"{coll}__{did}.json"); jd(data, f); idx.append({"collection": coll, "doc_id": did, "file_path": f})
    jd(idx, os.path.join(EXP, "_index.json"))
    print(json.dumps({"exported": len(idx), "queue": sum(1 for r in rows if r[0] == "queue"), "careers": sum(1 for r in rows if r[0] == "careers"),
                      "index": os.path.join(EXP, "_index.json"), "tag": tag}, ensure_ascii=False))


def export(a):
    """texts.json from the writer: [{id, to?, subject?, body?, note?, lang, cv, docs:[doc keys], about?, facts?, subject_ar?, body_ar?}]"""
    new = {j["id"]: j for j in jl(os.path.join(a.run, "new.json"), [])}
    texts = jl(os.path.join(a.run, "texts.json"), [])
    run = os.path.basename(a.run.rstrip("/")).replace("_", "-"); n = max(max_n(a.desk), 5000); rows = []
    for t in texts:
        j = dict(new.get(t["id"], {}), **t); lang = t.get("lang", "AR"); cv = t.get("cv", "Full")
        urls, names = _docs_for(t.get("docs") or [])
        if j.get("method") == "email" and j.get("to", j.get("apply_email")):
            j["to"] = j.get("to") or j["apply_email"]; n += 1
            rows.append(("queue", f"job-{run}-{t['id']:02d}", _queue_doc(n, run, j, lang, cv, "وظيفة معلنة", True, urls, names)))
        else:
            cv_url, send_name = _cv(lang, cv)
            A = _assets(); have = {d["name"] for d in A["docs"].values()}
            rows.append(("careers", f"job-{run}-{t['id']:02d}", {
                "name": j.get("org", ""), "title": j.get("title", ""), "country": j.get("country", ""), "city": j.get("city", ""),
                "url": j.get("url", ""), "website": j.get("website", ""), "type": "وظيفة معلنة", "priority": True, "rank": t["id"],
                "apply_method": j.get("method", "website"), "deadline": j.get("deadline", ""), "posted": j.get("posted", ""),
                "source_site": j.get("source_site", ""), "requirements": j.get("requirements", []),
                "documents": j.get("documents", []), "documents_ready": names, "documents_urls": urls,
                "note": t.get("note") or t.get("body", ""), "lang": lang, "cv_url": cv_url, "send_name": send_name,
                "contact": j.get("contact", ""), "web_note": t.get("web_note") or j.get("description", "")[:400],
                "applied": False, "together_requested": False, "found_at": P.today().isoformat()}))
    _write_export(rows, "jobs")


# ---------------------------------------------------------------- recruitment offices
def _office_rows():
    wb = load_workbook(os.path.join(JOBS, "recruitment_offices.xlsx"), data_only=True)
    cancelled = {norm(r[1]) for r in wb["ملغاة – لا تتعامل"].iter_rows(min_row=2, values_only=True) if r[1]}
    full = {}
    for r in wb["كل المكاتب"].iter_rows(min_row=2, values_only=True):
        if r[3]: full[norm(r[3])] = {"type": r[4] or "", "website": r[9] or "", "city": r[10] or "", "notes": r[13] or "", "method": r[5] or ""}
    out = []
    for r in wb["الإيميلات"].iter_rows(min_row=2, values_only=True):
        n_, country, imp, org, em, trust = (list(r) + [None] * 6)[:6]
        if not em or "@" not in str(em): continue
        em = re.sub(r"\s*\(.*?\)\s*", "", str(em)).strip().lower(); raw_trust = str(trust or "")
        if "قديم" in str(r) or "غير ذات صلة" in str(imp or "") or str(imp or "").strip() == "مرجع" or norm(org) in cancelled: continue
        if not raw_trust.startswith("مؤكد"): continue
        info = full.get(norm(org), {})
        out.append({"org": org, "country": AR2EN.get(country, country), "importance": imp or "", "rank": IMPORTANCE.get(imp, 9), "to": em,
                    "trust": raw_trust, **info})
    out.sort(key=lambda x: (x["rank"], ["Jordan", "Qatar", "UAE", "Saudi", "Kuwait", "Bahrain", "Oman", "International"].index(x["country"])
                            if x["country"] in ("Jordan", "Qatar", "UAE", "Saudi", "Kuwait", "Bahrain", "Oman", "International") else 9))
    return out


def offices(a):
    log = jl(OFFLOG, {}); led = {str(e.get("email", "")).strip().lower() for e in P.load_ledger() if e.get("channel") == "email"}
    queued = {str(x.get("to", "")).strip().lower() for x in desk_docs(a.desk, "queue") if x.get("status") not in ("sent", "skipped", "failed")}
    today = P.today(); after = int(OFF_POLICY.get("resend_after_days", 182))
    rows = _office_rows(); first, again = [], []
    seen = set()
    for o in rows:
        if o["to"] in queued or o["to"] in seen: continue  # same inbox listed under several countries -> one message only
        seen.add(o["to"])
        # golden rule 2: the same organisation already contacted (any address, this or the old system's log) -> skip
        chk = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "log_tool.py"), "check", "--email", o["to"], "--name", _office_name(o, "EN")],
                             capture_output=True, text=True)
        if chk.returncode != 0 and not log.get(o["to"], {}).get("last_sent"): continue
        last = log.get(o["to"], {}).get("last_sent")
        if not last and o["to"] not in led: first.append(dict(o, reminder=False))
        elif last and (today - datetime.date.fromisoformat(last[:10])).days >= after: again.append(dict(o, reminder=True, last_sent=last))
    # first contact for every office before any 6-month reminder
    pick = (first + sorted(again, key=lambda x: x["last_sent"]))[:max(0, a.count)]
    for i, o in enumerate(pick, 1): o["id"] = i
    jd(pick, os.path.join(a.run, "offices_selection.json"))
    print(json.dumps({"selected": len(pick), "first_contact_left": len(first), "reminders_due": len(again), "total_confirmed": len(rows)}, ensure_ascii=False))


INTL_OFFICE = re.compile(r"seekteachers|edvectus|teach\s*away|international school|\bIB\b|qatar foundation|مؤسسة قطر|qf\.org\.qa|qatar academy", re.I)


def _office_kind(o):
    """(intl, school): international agencies/schools get English; a school listed among the offices gets the NoPhD CV."""
    txt = " ".join(str(o.get(k) or "") for k in ("org", "website", "type"))
    school = any(w in str(o.get(k) or "") for k in ("type", "org") for w in ("مدرسة", "مدارس", "جامعة", "كلية", "أكاديمية")) or re.search(r"\.edu\b|\.sch\b", str(o.get("to") or "")) is not None or re.search(r"\bschool|universit|college|academy", txt, re.I) is not None
    return o["country"] == "International" or bool(INTL_OFFICE.search(txt)), school


def _office_name(o, lang):
    parts = [p.strip() for p in str(o["org"]).split("/") if p.strip()]
    if lang == "AR":
        name = next((p for p in parts if re.search(r"[\u0600-\u06FF]", re.sub(r"\(.*?\)", "", p))), parts[0])
    else:
        name = next((p for p in reversed(parts) if not re.search(r"[\u0600-\u06FF]", re.sub(r"\(.*?\)", "", p))), parts[-1])
    return re.sub(r"\s*\(.*?\)\s*", " ", name).strip()


def _office_template(o):
    intl, school = _office_kind(o)
    if intl:
        name = _office_name(o, "EN")
        if school:
            subj = "Application – Special Education / Learning Support Teacher | Amer AlSaaideh"
            body = ("Dear " + name + " Hiring Team,\n\n"
                    "I am Amer Abdeljalil, a special education specialist with an MA in Special Education (Excellent) and over five years of experience "
                    "in inclusive education, resource rooms, IEPs and teacher training. I worked in Qatar and lectured at Yarmouk University.\n\n"
                    "I am applying for a Special Education or Learning Support Teacher position at " + name + ". "
                    "My CV is attached in English and Arabic.")
            return "EN", subj, body
        subj = ("Updated CV – " if o["reminder"] else "CV – ") + "Special Education Specialist | Amer AlSaaideh"
        body = ("Dear " + name + " Team,\n\n"
                + ("I sent you my CV some months ago and I am sharing my updated CV in case you have a suitable opening.\n\n" if o["reminder"] else "")
                + "I am Amer Abdeljalil, a special education specialist with an MA in Special Education (Excellent) and over five years of experience "
                  "in inclusive education, resource rooms, IEPs and teacher training. I worked in Qatar and lectured at Yarmouk University.\n\n"
                  "I would be grateful if you would consider me for special education, inclusion or learning support roles in the Gulf or Jordan. "
                  "My CV is attached in English and Arabic.")
        return "EN", subj, body
    subj = ("تحديث السيرة الذاتية – " if o["reminder"] else "سيرة ذاتية – ") + "أخصائي تربية خاصة | عامر السعايدة"
    body = ("السادة " + _office_name(o, "AR") + " المحترمين،\nتحية طيبة، وبعد،\n\n"
            + ("أرسلت لكم سيرتي الذاتية قبل أشهر، وأرفق لكم النسخة المحدّثة لعلها تناسب إحدى الفرص لديكم.\n\n" if o["reminder"] else "")
            + "أنا عامر عبد الجليل، أخصائي تربية خاصة، أحمل ماجستير التربية الخاصة بتقدير امتياز، ولدي خبرة تزيد على خمس سنوات في التعليم الدامج "
              "وغرف المصادر وإعداد الخطط التربوية الفردية وتدريب المعلمين. عملت في قطر، ودرّست في جامعة اليرموك.\n\n"
              "أرجو النظر في ترشيحي لوظائف التربية الخاصة أو التعليم الدامج أو غرف المصادر في الأردن أو الخليج. "
              "مرفق سيرتي الذاتية بالعربية والإنجليزية.")
    return "AR", subj, body


def office_export(a):
    sel = jl(os.path.join(a.run, "offices_selection.json"), [])
    texts = {t["id"]: t for t in jl(os.path.join(a.run, "offices_texts.json"), []) or []}
    run = os.path.basename(a.run.rstrip("/")).replace("_", "-"); n = max(max_n(a.desk), 7000); rows = []
    for o in sel:
        lang, subj, body = _office_template(o)
        t = texts.get(o["id"], {}); lang = t.get("lang", lang)
        cv = "NoPhD" if _office_kind(o)[1] else "Full"
        other = "EN" if lang == "AR" else "AR"; ou, on = _cv(other, cv)
        n += 1
        d = _queue_doc(n, run, dict(o, subject=t.get("subject", subj), body=t.get("body", body), about=o.get("type", ""),
                                    facts=[x for x in (o.get("city"), o.get("importance") and "الأهمية: " + o["importance"], o.get("trust")) if x],
                                    about_url=("https://" + o["website"]) if o.get("website") and not o["website"].startswith("http") else o.get("website", "")),
                       lang, cv, "مكتب توظيف", False, [ou], [on])
        d["reminder"] = bool(o.get("reminder")); d["office"] = True
        rows.append(("queue", f"off-{run}-{o['id']:02d}", d))
    _write_export(rows, "offices")


EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")


def find_emails(a):
    """candidate replacement addresses for a bounced message: public pages of the org (website + contact pages), same org only"""
    import urllib.request
    seen, out = set(), []
    base = a.website if a.website.startswith("http") else "https://" + a.website
    for path in ["", "/contact", "/contact-us", "/contactus", "/en/contact", "/careers", "/about"]:
        url = base.rstrip("/") + path
        try:
            html = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=15).read().decode("utf-8", "replace")
        except Exception:
            continue
        for e in EMAIL_RE.findall(html):
            e = e.lower().strip(".")
            if e in seen or e == a.bounced.lower() or e.endswith((".png", ".jpg", ".gif", ".webp")): continue
            seen.add(e); out.append({"email": e, "source": url})
    print(json.dumps(out, ensure_ascii=False, indent=1))


def resend(a):
    """bounced queue doc -> new 'ready' doc to another address of the same org (user must approve it again)"""
    d = jl(a.doc); d = d.get("data", d)
    old_to = d.get("to", "")
    led = {str(e.get("email", "")).strip().lower() for e in P.load_ledger()}
    if a.to.lower() in led or a.to.lower() == old_to.lower():
        sys.exit(f"{a.to} already contacted or same as bounced address")
    nd = {k: v for k, v in d.items() if k not in ("status", "sent_at", "approved_at", "smtp_queued_at", "error", "message_id", "edited")}
    nd.update(to=a.to, status="ready", priority=True, sent_at="", edited=False, resend_of=os.path.basename(a.doc)[:-5],
              warn=f"بديل عن الإيميل المرتد {old_to}. المصدر: {a.source}. راجعها واعتمدها من جديد.")
    out = os.path.join(EXP, f"queue__{os.path.basename(a.doc)[:-5]}-r{a.n}.json")
    jd(nd, out); jd([{"collection": "queue", "doc_id": os.path.basename(out)[7:-5], "file_path": out}], os.path.join(EXP, "_index.json"))
    print(json.dumps({"new_doc": os.path.basename(out)[7:-5], "to": a.to, "file": out}, ensure_ascii=False))


WEB = os.path.join(JOBS, "web_apply.json"); WEB_DONE = os.path.join(JOBS, "web_apply_done.json")


def web_apply_export(a):
    """careers docs the user marked "نقدّم معاً" -> output/jobs/web_apply.json for the Claude+Chrome session on the PC;
    prints the page updates for jobs the PC session reported in web_apply_done.json (applied / needs)"""
    done = {d["id"]: d for d in jl(WEB_DONE, []) or []}
    items, updates = [], []
    for f in glob.glob(os.path.join(a.desk, "careers", "*.json")):
        d = jl(f); x = d.get("data", d); cid = os.path.basename(f)[:-5]
        if cid in done and not (x.get("applied") and x.get("excluded")):
            r = done[cid]
            if r.get("applied"): updates.append({"doc_id": cid, "data": {"applied": True, "applied_at": r.get("at", ""), "applied_by": "claude", "together_requested": False,
                                                          "excluded": True, "excluded_at": r.get("at", "")}})  # applied -> hidden from the jobs tab
            elif r.get("needs"): updates.append({"doc_id": cid, "data": {"needs": r["needs"], "needs_fields": r.get("needs_fields", [])}})
            continue
        if x.get("together_requested") and not x.get("applied"):
            items.append({"id": cid, **{k: x.get(k) for k in ("title", "name", "country", "city", "url", "apply_method", "deadline", "requirements",
                                                              "documents", "documents_ready", "note", "lang", "send_name", "cv_url", "extra_cv_urls")}})
    jd(items, WEB)
    print(json.dumps({"to_apply": len(items), "page_updates": updates}, ensure_ascii=False))


def mark_offices(a):
    log = jl(OFFLOG, {}); n = 0
    for x in desk_docs(a.desk, "queue"):
        if x.get("office") and x.get("status") == "sent":
            to = str(x.get("to", "")).strip().lower(); s = str(x.get("sent_at") or P.today().isoformat())[:10]
            r = log.setdefault(to, {"org": x.get("name"), "count": 0, "sent": []})
            if s not in r["sent"]: r["sent"].append(s); r["count"] = len(r["sent"]); r["last_sent"] = max(r["sent"]); n += 1
    jd(log, OFFLOG); print("offices marked", n)


def dash_export(a):
    rows = []
    for name in ("summary", "countries", "daily", "alerts"):
        rows.append(("dash", name, {"rows": jl(os.path.join(P.DASH, name + ".json"), []), "at": datetime.datetime.now(P.TZ).strftime("%Y-%m-%d %H:%M")}))
    _write_export(rows, "dash")


def main():
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest="cmd", required=True)
    x = sp.add_parser("sites"); x.add_argument("--run", required=True)
    x = sp.add_parser("dedup"); x.add_argument("--run", required=True); x.add_argument("--desk"); x.add_argument("--dry-run", action="store_true")
    x = sp.add_parser("export"); x.add_argument("--run", required=True); x.add_argument("--desk")
    x = sp.add_parser("offices"); x.add_argument("--run", required=True); x.add_argument("--count", type=int, required=True); x.add_argument("--desk")
    x = sp.add_parser("office-export"); x.add_argument("--run", required=True); x.add_argument("--desk")
    x = sp.add_parser("mark-offices"); x.add_argument("--desk", required=True)
    x = sp.add_parser("web-apply-export"); x.add_argument("--desk", required=True)
    x = sp.add_parser("find-emails"); x.add_argument("--website", required=True); x.add_argument("--bounced", required=True)
    x = sp.add_parser("resend"); x.add_argument("--doc", required=True, help="desk dump json of the bounced queue doc"); x.add_argument("--to", required=True); x.add_argument("--source", required=True); x.add_argument("--n", default="1")
    sp.add_parser("dash-export")
    a = ap.parse_args()
    {"sites": sites, "dedup": dedup, "export": export, "offices": offices, "office-export": office_export,
     "mark-offices": mark_offices, "dash-export": dash_export, "find-emails": find_emails, "resend": resend, "web-apply-export": web_apply_export}[a.cmd](a)


if __name__ == "__main__":
    main()
