import os, json, base64, random, requests, pandas as pd, streamlit as st
from datetime import timedelta, date

st.set_page_config(page_title="OPSC ASO Prep", page_icon="🎯", layout="centered")
import db
import gens
from syllabus import SYLLABUS, QUANT

TOTAL, S, EXAM = 50, st.session_state, date(2027, 1, 17)
for k, v in dict(qs=[], i=0, ans={}, ctx=None, img=None, fb={}, doubts={}, sid=0, live=False, rev=set()).items():
    S.setdefault(k, v)
if "bank" not in S:
    try: S.bank, S.att = db.load()
    except Exception as e:
        S.bank, S.att = {}, []; st.warning(f"DB load error: {e}")

ai = lambda q: "ABCD".index(str(q["answer"]).strip()[:1].upper())
def sec(k):
    try: return st.secrets.get(k, "")
    except Exception: return ""

st.markdown("""<style>
.block-container{padding-top:1rem;max-width:880px}
.hero{padding:22px;border-radius:20px;background:linear-gradient(135deg,#6366f1,#8b5cf6 55%,#ec4899);color:#fff;margin-bottom:12px;box-shadow:0 6px 20px rgba(99,102,241,.35)}
.hero h2{margin:0;color:#fff}.hero p{margin:4px 0 0;opacity:.92}
.kpi{border-radius:16px;padding:14px 16px;color:#fff;box-shadow:0 4px 14px rgba(0,0,0,.18);margin-bottom:8px}
.kpi .t{font-size:.78rem;opacity:.92}.kpi .v{font-size:1.8rem;font-weight:700;line-height:1.2}.kpi .s{font-size:.72rem;opacity:.88}
.stButton>button{border-radius:12px;font-weight:600}
div[role=radiogroup] label{border:1px solid rgba(128,128,128,.35);border-radius:12px;padding:8px 12px;margin-bottom:6px}
</style>""", unsafe_allow_html=True)

with st.sidebar:
    st.header("⚙️ Settings")
    goal = st.number_input("Daily goal (questions)", 10, 1000, 200, 10)
    rev_cap = st.slider("Ek set me max revision (galat) questions", 0, 10, 5)
    st.caption("☁️ Cloud DB connected" if db.CLOUD else "💾 Local mode (Supabase nahi juda)")
    if S.get("db_err"): st.error(f"DB save error: {S.db_err}")

def pdf_bytes():
    from fpdf import FPDF
    p = FPDF(); p.add_page()
    if os.path.exists("font.ttf"):  # Odia/Hindi ke liye Unicode font (README dekhein)
        p.add_font("U", fname="font.ttf"); p.set_font("U", size=11); t = str
    else:
        p.set_font("Helvetica", size=11); t = lambda s: str(s).encode("latin-1", "replace").decode("latin-1")
    w = lambda s: p.multi_cell(0, 6, t(s), new_x="LMARGIN", new_y="NEXT")
    w("OPSC ASO 2026 - Practice Set\n")
    for n, q in enumerate(S.qs, 1):
        w(f"Q{n}. {q['q']}")
        for j, o in enumerate(q["options"]): w(f"   {'ABCD'[j]}) {o}")
        w(f"Answer: {'ABCD'[ai(q)]}\nSolution: {q.get('solution', '')}")
        if q.get("formula"): w(f"Formula: {q['formula']}")
        for x in q.get("tricks") or []: w(f"Trick: {x}")
        w("")
    return bytes(p.output())

def fill(sub, top, qs):
    """Bank ke unseen + revision ke baad, baaki questions code se (offline) banao; duplicate bank me nahi jaate."""
    for _ in range(5):
        if len(qs) >= TOTAL: break
        new = db.add(S.bank, S.att, gens.make(top, 60), sub, top, 1.0)
        qs += new[: TOTAL - len(qs)]
    return qs

def importer():
    sub = st.selectbox("Subject", list(SYLLABUS), key="isub"); top = st.selectbox("Topic", SYLLABUS[sub], key="itop")
    c1, c2, c3 = st.columns(3)
    n = c1.selectbox("Kitne questions", [10, 25, 50], 1); diff = c2.selectbox("Difficulty", ["Easy", "Medium", "Hard"], 1)
    lang = c3.selectbox("Explanation", ["Hinglish", "English", "Hindi", "Odia"])
    img = st.checkbox("📷 Mere paas sample question ki image hai (chatbot me attach karungi)")
    quant = sub in QUANT
    stems = [r["data"]["q"][:55] for r in S.bank.values() if r["subject"] == sub and r["topic"] == top]
    prev = "; ".join(random.sample(stems, min(30, len(stems)))) or "none"
    src = "from the attached image: identify its question type, topic and pattern, then write NEW questions of the SAME type (never copy it)" if img else f"for Subject: {sub} | Topic: {top}"
    rules = ("If maths/reasoning/aptitude: 'formula' = standard formula(s) used; 'tricks' = 2 proven short tricks (solvable <30 sec) + 1 extra shortcut, each verified on THIS question. Otherwise formula='' and tricks=[]."
             if quant else "'formula'='' ; 'tricks' = at most 1 mnemonic/elimination tip. 'solution' must state the fact with context (Article/year/place). Use only facts you are certain about.")
    prompt = f"""You are a senior question-setter for OPSC Assistant Section Officer (ASO) 2026, Odisha: objective MCQ, 10th-standard level, -0.25 negative marking.
Create {n} NEW distinct MCQs {src}. Difficulty: {diff}. Questions in English (Odia topics in Odia script). Explanation language: {lang}.
Cover varied angles and sub-areas. Each has 4 options and exactly ONE correct. First write the full step-by-step "solution" (verify it), THEN set "answer" to match it. {rules}
Do NOT repeat or paraphrase these already-asked questions: {prev}
Return ONLY a JSON array (no markdown). Item keys: "q", "options" (4 strings, no A/B/C/D prefix), "solution", "answer" ("A"|"B"|"C"|"D"), "formula", "tricks" (list of strings). Use $...$ for maths."""
    st.markdown("**Step 1** – ye prompt copy karke claude.ai / gemini.google.com / chatgpt.com me paste karein (image ho to wahin attach karein):")
    st.code(prompt, language="text")
    st.markdown("**Step 2** – chatbot ka JSON jawab yahan paste karein:")
    txt = st.text_area("JSON jawab", height=180, label_visibility="collapsed")
    if st.button("✅ Bank me jodein", type="primary", width="stretch") and txt.strip():
        try:
            items = json.loads(txt[txt.find("["): txt.rfind("]") + 1])
            good = [q for q in items if len(q.get("options", [])) == 4 and str(q.get("answer", "?"))[:1].upper() in list("ABCD")]
            new = db.add(S.bank, S.att, good, sub, top, .92 if quant else .75)
            st.success(f"✅ {len(new)} naye jude · {len(good) - len(new)} duplicate hataye · {len(items) - len(good)} invalid. Ab 📚 Practice se shuru karein.")
        except Exception as e:
            st.error(f"JSON padh nahi paya: {e}")

def start(ctx, qs, rev=(), img=None):
    S.update(qs=list(qs), i=0, ans={}, ctx=ctx, img=img, fb={}, sid=S.sid + 1, live=True, rev=set(rev))

def quiz():
    c = S.ctx
    if st.button("🏠 Home / Dashboard", key="home"): S.live = False; st.rerun()
    n, i = len(S.qs), S.i
    tot = n
    if not n: st.info("Koi question nahi mila."); return
    right = sum(ai(S.qs[k]) == v for k, v in S.ans.items()); wrong = len(S.ans) - right
    st.caption(f"✅ {right}   ❌ {wrong}   |   Marks: {right - 0.25 * wrong:.2f}")
    if i >= n:
        st.balloons(); st.success(f"🏁 Set complete! Score: {right - 0.25 * wrong:.2f} / {n}"); return
    q = S.qs[i]
    st.progress((i + 1) / tot, text=f"Q{i + 1}/{tot}" + ("  ·  🔁 Revision" if q.get("qid") in S.rev else ""))
    st.markdown(f"### {q['q']}")
    opts = [f"{'ABCD'[j]}. {o}" for j, o in enumerate(q["options"])]
    pick = st.radio("Options", opts, index=S.ans.get(i), key=f"r{S.sid}_{i}", disabled=i in S.ans, label_visibility="collapsed")
    if pick and i not in S.ans:
        S.ans[i] = opts.index(pick)
        db.record(S.bank, S.att, q["qid"], S.ans[i] == ai(q)); st.rerun()
    if i in S.ans:
        a = ai(q)
        if S.ans[i] == a: st.success("✅ Sahi jawab!")
        else: st.error(f"❌ Galat. Sahi answer: {opts[a]}  (ye question revision me wapas aayega)")
        st.markdown("**📝 Solution**\n\n" + str(q.get("solution", "")))
        if q.get("formula"): st.info("📐 Formula: " + str(q["formula"]))
        for t in q.get("tricks") or []: st.warning("⚡ " + str(t))
    b1, b2 = st.columns(2)
    if b1.button("⬅️ Prev", disabled=i == 0, width="stretch"): S.i -= 1; st.rerun()
    if b2.button("Next ➡️", width="stretch"): S.i += 1; st.rerun()

def kpi(t, v, s, g):
    return f"<div class='kpi' style='background:{g}'><div class='t'>{t}</div><div class='v'>{v}</div><div class='s'>{s}</div></div>"

def dashboard():
    COLS = ["qid", "subject", "topic", "correct", "day"]
    df = pd.DataFrame(S.att, columns=COLS); df["correct"] = df["correct"].astype(float)
    t, d = str(db.today()), None
    d = df[df.day == t]; nt = len(d); acc = int(100 * d.correct.mean()) if nt else 0
    due = len(db.due_rows(S.bank))
    days, s, x = set(df.day), 0, db.today()
    if str(x) not in days: x -= timedelta(1)
    while str(x) in days: s += 1; x -= timedelta(1)
    c = st.columns(4)
    for col, a in zip(c, [("Aaj ke questions", f"{nt}", f"goal {goal}", "linear-gradient(135deg,#6366f1,#4f46e5)"),
                          ("Aaj ki accuracy", f"{acc}%", f"{int(d.correct.sum())} sahi", "linear-gradient(135deg,#10b981,#059669)"),
                          ("Revision due", f"{due}", "galat questions", "linear-gradient(135deg,#f59e0b,#d97706)"),
                          ("🔥 Streak", f"{s} din", f"total {len(df)} Qs", "linear-gradient(135deg,#ec4899,#be185d)")]):
        col.markdown(kpi(*a), unsafe_allow_html=True)
    st.progress(min(nt / goal, 1.0), text=f"Daily goal: {nt}/{goal}")
    if due and st.button(f"🔁 Revision shuru karo ({due} due)", type="primary", width="stretch"):
        rows = db.due_rows(S.bank)[:TOTAL]
        start(dict(gen=False, sub="", topic="", quant=False, img=False), [r["data"] for r in rows], {r["qid"] for r in rows}); st.rerun()
    if df.empty: st.info("Abhi koi practice nahi hui. 📚 Practice tab se shuru karein!"); return
    a, b = st.columns(2)
    idx = [str(db.today() - timedelta(i)) for i in range(13, -1, -1)]
    a.subheader("📈 Last 14 din"); a.bar_chart(df.groupby("day").size().reindex(idx, fill_value=0))
    b.subheader("🎯 Subject accuracy %"); b.bar_chart((df.groupby("subject").correct.mean() * 100).round())
    st.subheader("⚠️ Weak topics (min 5 attempts)")
    g = df.groupby(["subject", "topic"]).agg(Attempts=("correct", "size"), Accuracy=("correct", lambda v: round(100 * v.mean()))).reset_index()
    g = g[g.Attempts >= 5].sort_values("Accuracy").head(8)
    st.dataframe(g, hide_index=True, width="stretch",
                 column_config={"Accuracy": st.column_config.ProgressColumn("Accuracy", min_value=0, max_value=100, format="%d%%")})

if S.live:
    quiz()
else:
    st.markdown(f"<div class='hero'><h2>🎯 OPSC ASO 2026</h2><p>Exam me <b>{(EXAM - db.today()).days} din</b> baaki · 17 Jan 2027 · −0.25 negative marking</p></div>", unsafe_allow_html=True)
    if not db.CLOUD: st.warning("⚠️ Cloud DB juda nahi: Streamlit restart par progress/question bank ud sakta hai. README me Supabase setup (5 min) dekhein.")
    page = st.radio("nav", ["🏠 Dashboard", "📚 Practice", "📥 Import"], horizontal=True, label_visibility="collapsed")
    if page.endswith("Dashboard"): dashboard()
    elif page.endswith("Practice"):
        sub = st.selectbox("Subject", list(SYLLABUS)); top = st.selectbox("Topic", SYLLABUS[sub])
        rows = [r for r in S.bank.values() if r["subject"] == sub and r["topic"] == top]
        st.caption(f"🗂️ Bank: {len(rows)} saved · {sum(r['seen'] == 0 for r in rows)} unseen · 🔁 {len(db.due_rows(S.bank, sub, top))} revision due")
        st.caption("⚡ Is topic ke questions app khud banata hai (no AI, answer+tricks guaranteed sahi)" if gens.has(top) else "📥 Is topic ke questions 'Import' tab se laayein")
        if st.button("🚀 50 Questions shuru karo", type="primary", width="stretch"):
            qs, rev = db.pick(S.bank, sub, top, rev_cap)
            if gens.has(top): qs = fill(sub, top, qs)
            if qs: start(dict(sub=sub, topic=top, quant=sub in QUANT), qs, rev); st.rerun()
            else: st.warning("Is topic ka bank khaali hai. 📥 Import tab se questions jodein.")
    else: importer()
with st.sidebar:
    if S.qs:
        try: st.download_button("📄 PDF download", pdf_bytes(), "opsc_aso_practice.pdf", "application/pdf", width="stretch")
        except Exception as e: st.caption(f"PDF error: {e}")
