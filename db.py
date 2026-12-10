"""Question bank + progress. Supabase (permanent) ya local bank.json (fallback)."""
import json, os, re, random, hashlib, requests, streamlit as st
from datetime import datetime, timedelta, timezone

IST = timezone(timedelta(hours=5, minutes=30))
today = lambda: datetime.now(IST).date()
GAP = [1, 3, 7, 15, 30]  # galat question ka revision gap (din), box ke hisab se

def _s(k):
    try: return st.secrets.get(k, "")
    except Exception: return ""
URL, KEY, FILE = _s("SUPABASE_URL").rstrip("/"), _s("SUPABASE_KEY"), "bank.json"
CLOUD = bool(URL and KEY)
_H = {"apikey": KEY, "Authorization": f"Bearer {KEY}", "Content-Type": "application/json",
      "Prefer": "resolution=merge-duplicates,return=minimal"}

def load():
    if CLOUD:
        def get(t, o_by):
            rows, o = [], 0
            while True:
                r = requests.get(f"{URL}/rest/v1/{t}?select=*&order={o_by}&limit=1000&offset={o}", headers=_H, timeout=30)
                r.raise_for_status(); rows += r.json(); o += 1000
                if len(r.json()) < 1000: return rows
        return {r["qid"]: r for r in get("bank", "qid")}, get("attempts", "id")
    if os.path.exists(FILE):
        d = json.load(open(FILE, encoding="utf-8")); return d["bank"], d["att"]
    return {}, []

def _save(bank, att, *jobs):  # jobs = (table, rows)
    try:
        if CLOUD:
            for t, rows in jobs:
                requests.post(f"{URL}/rest/v1/{t}", headers=_H, data=json.dumps(rows), timeout=30).raise_for_status()
        else:
            json.dump({"bank": bank, "att": att}, open(FILE, "w", encoding="utf-8"), ensure_ascii=False)
    except Exception as e:
        st.session_state["db_err"] = str(e)

_tok = lambda s: set(re.sub(r"[\W_]+", " ", s.lower()).split())
_qid = lambda q: hashlib.md5(" ".join(re.sub(r"[\W_]+", " ", q["q"].lower()).split()).encode()).hexdigest()[:16]

def add(bank, att, qs, sub, topic, thr):
    """Sirf naye (non-duplicate) questions bank me jodta hai; unhe return karta hai."""
    pool = [_tok(r["data"]["q"]) for r in bank.values() if r["subject"] == sub and r["topic"] == topic]
    new, rows = [], []
    for q in qs:
        t = _tok(q["q"])
        if any(len(t & p) / max(1, len(t | p)) >= thr for p in pool): continue
        pool.append(t); q["qid"] = _qid(q)
        if q["qid"] in bank: continue
        row = dict(qid=q["qid"], subject=sub, topic=topic, data=q, seen=0, wrong=0, box=0, due=None, last=None)
        bank[q["qid"]] = row; rows.append(row); new.append(q)
    if rows: _save(bank, att, ("bank", rows))
    return new

def due_rows(bank, sub=None, topic=None):
    t = str(today())
    return [r for r in bank.values() if r["wrong"] and r["due"] and r["due"] <= t
            and (sub is None or r["subject"] == sub) and (topic is None or r["topic"] == topic)]

def pick(bank, sub, topic, n_rev, total=50):
    """Aaj ka set: max n_rev revision (galat kiye hue) + baaki bank ke unseen questions."""
    rev = due_rows(bank, sub, topic); random.shuffle(rev); rev = rev[:n_rev]
    fresh = [r for r in bank.values() if r["subject"] == sub and r["topic"] == topic and r["seen"] == 0]
    qs = [r["data"] for r in rev + fresh[:total - len(rev)]]
    random.shuffle(qs)
    return qs, {r["qid"] for r in rev}

def record(bank, att, qid, ok):
    r, d = bank[qid], today()
    r["seen"] += 1; r["last"] = str(d)
    if not ok:
        r["wrong"] += 1; r["box"] = 0; r["due"] = str(d + timedelta(days=GAP[0]))
    elif r["wrong"]:  # sirf pehle galat hue questions hi revise hote hain
        r["box"] += 1; r["due"] = str(d + timedelta(days=GAP[r["box"]])) if r["box"] < len(GAP) else None
    a = dict(qid=qid, subject=r["subject"], topic=r["topic"], correct=ok, day=str(d)); att.append(a)
    _save(bank, att, ("bank", [r]), ("attempts", [a]))
