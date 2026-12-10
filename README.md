# OPSC ASO 2026 – Practice Hub (No API key)

**API key ki zaroorat nahi.**
- **Maths (14 topics) + Reasoning (10 topics):** app khud unlimited questions banata hai, formula + short tricks ke saath. Answer code se nikalta hai, isliye galat nahi hota.
- **GK, English, Odia, Computer + figure-based reasoning:** 📥 Import tab me prompt copy karke free chatbot (claude.ai / gemini.google.com / chatgpt.com) me paste karein. Wahan se mila JSON wapas paste karein. Image-based practice ke liye wahi image chatbot me attach karein.
- Har question bank me save hota hai → naya set unseen questions se banta hai (repeat nahi). Galat questions 1/3/7/15/30 din baad wapas aate hain (max 5 per set).

## Run
    pip install -r requirements.txt
    streamlit run app.py

## Streamlit Cloud: GitHub par ye files daalein
app.py, db.py, gens.py, syllabus.py, requirements.txt → share.streamlit.io → main file `app.py`.

## Progress permanent rakhna (optional, free)
Supabase ke bina `bank.json` use hota hai jo Streamlit Cloud restart par reset ho sakti hai. Supabase me SQL Editor me:

    create table bank(qid text primary key, subject text, topic text, data jsonb,
      seen int default 0, wrong int default 0, box int default 0, due date, last date);
    create table attempts(id bigserial primary key, qid text, subject text, topic text, correct boolean, day date);
    alter table bank disable row level security;
    alter table attempts disable row level security;
App Settings → Secrets:

    SUPABASE_URL = "https://xxxx.supabase.co"
    SUPABASE_KEY = "anon-key"

Odia/Hindi PDF ke liye Unicode TTF ko `font.ttf` naam se repo me rakhein.
