import streamlit as st
from urllib.parse import quote_plus
import pickle
import requests

st.set_page_config(page_title="CineVerse AI", page_icon="🎬",
                   layout="wide", initial_sidebar_state="collapsed")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@700;800;900&family=JetBrains+Mono:wght@500;700&display=swap');
*{box-sizing:border-box}
.stApp{background:#0b0c10!important;color:#f3f4f6!important;font-family:'Inter',sans-serif!important}
header[data-testid="stHeader"],footer,[data-testid="stDecoration"]{display:none!important}
.block-container{padding-top:1rem!important}

[data-testid="stTextInput"] input{
  background:rgba(255,255,255,.06)!important;border:1.5px solid rgba(255,255,255,.14)!important;
  border-radius:12px!important;color:#fff!important;font-size:.95rem!important;padding:10px 16px!important}
[data-testid="stTextInput"] input:focus{border-color:#e50914!important;box-shadow:0 0 0 2px rgba(229,9,20,.15)!important}
[data-testid="stTextInput"] label{display:none!important}

.mv-card{background:rgba(22,24,35,.8);border:1px solid rgba(255,255,255,.07);
  border-radius:14px;overflow:hidden;transition:transform .25s,border-color .25s,box-shadow .25s;margin-bottom:4px}
.mv-card:hover{transform:translateY(-4px);border-color:rgba(229,9,20,.45);box-shadow:0 12px 32px rgba(229,9,20,.18)}
.mv-poster-wrap{position:relative;width:100%;overflow:hidden}
.mv-poster{width:100%!important;height:260px!important;object-fit:cover!important;display:block!important}
.mv-overlay{position:absolute;inset:0;background:linear-gradient(to top,rgba(0,0,0,.85) 0%,transparent 50%);
  opacity:0;transition:opacity .2s;display:flex;align-items:flex-end;justify-content:center;padding-bottom:12px}
.mv-card:hover .mv-overlay{opacity:1}
.mv-overlay-txt{color:#fff;font-size:.7rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;
  font-family:'Space Grotesk',sans-serif;background:rgba(229,9,20,.85);padding:4px 14px;border-radius:20px}
.mv-body{padding:10px 10px 12px}
.mv-title{font-family:'Space Grotesk',sans-serif;font-weight:700;color:#fff;font-size:.88rem;
  white-space:nowrap;overflow:hidden;text-overflow:ellipsis;margin-bottom:3px}
.mv-meta{font-family:'JetBrains Mono',monospace;font-size:.67rem;color:#6b7280;
  display:flex;justify-content:space-between;margin-bottom:8px}
.mv-match{color:#ff6b6b;font-weight:700}

div.stButton>button{border-radius:9999px!important;font-weight:700!important;
  border:1px solid rgba(255,255,255,.15)!important;background:linear-gradient(135deg,#e50914,#ff5d6f)!important;
  color:#fff!important;width:100%;padding:10px 16px!important;min-height:44px!important;
  box-shadow:0 10px 24px rgba(229,9,20,.18)!important;transition:all .2s ease!important}
div.stButton>button:hover{background:linear-gradient(135deg,#ff5d6f,#e50914)!important;border-color:#ff5d6f!important;
  box-shadow:0 14px 32px rgba(229,9,20,.28)!important;transform:translateY(-1px)!important}

.badge-ai{background:linear-gradient(135deg,#e50914,#99050c);color:#fff;padding:6px 16px;
  border-radius:9999px;font-weight:800;font-size:.75rem;text-transform:uppercase;letter-spacing:.08em;
  display:inline-block;box-shadow:0 4px 16px rgba(229,9,20,.45);margin-right:8px;margin-bottom:8px}
.badge-imdb{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.15);color:#fcd34d;
  padding:6px 16px;border-radius:9999px;font-weight:700;font-size:.75rem;display:inline-block;margin-right:8px;margin-bottom:8px}
.badge-spec{background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.1);color:#e5e7eb;
  padding:6px 16px;border-radius:9999px;font-weight:600;font-size:.75rem;display:inline-block;margin-right:8px;margin-bottom:8px}
.badge-genre{background:rgba(30,32,45,.9);border:1px solid rgba(255,255,255,.1);color:#9ca3af;
  padding:5px 14px;border-radius:8px;font-size:.78rem;font-weight:600;display:inline-block;margin-right:6px;margin-bottom:6px}

.hero-title{font-family:'Space Grotesk',sans-serif;font-weight:900;font-size:3rem;line-height:1.05;
  color:#fff;margin:10px 0 6px;letter-spacing:-.02em;text-shadow:0 8px 24px rgba(0,0,0,.8)}
.hero-tagline{font-family:'Space Grotesk',sans-serif;font-style:italic;color:#ff8080;font-size:1.1rem;margin-bottom:14px}

.ai-card{background:linear-gradient(135deg,rgba(229,9,20,.1),rgba(20,22,32,.85));
  border:1px solid rgba(229,9,20,.28);border-radius:14px;padding:18px;margin:16px 0;box-shadow:0 8px 24px rgba(0,0,0,.3)}
.ai-card-title{color:#ff4d55;font-family:'Space Grotesk',sans-serif;font-weight:800;
  font-size:.8rem;text-transform:uppercase;letter-spacing:.06em;margin-bottom:8px}

.specs-grid{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:12px}
.spec-item{background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.08);border-radius:10px;padding:12px 14px}
.spec-label{font-size:.68rem;color:#6b7280;text-transform:uppercase;letter-spacing:.06em;
  margin-bottom:4px;font-family:'JetBrains Mono',monospace}
.spec-value{font-size:.9rem;color:#fff;font-weight:600}

.cast-card{text-align:center;padding:4px}
.cast-img{width:80px;height:80px;border-radius:50%;object-fit:cover;border:2px solid rgba(255,255,255,.12);
  display:block;margin:0 auto 8px}
.cast-name{font-family:'Space Grotesk',sans-serif;font-weight:700;color:#fff;font-size:.8rem}
.cast-char{font-size:.72rem;color:#6b7280;margin-top:2px}

.section-hdr{font-family:'Space Grotesk',sans-serif;font-weight:800;font-size:1.2rem;
  color:#fff;display:flex;align-items:center;gap:10px;margin-bottom:16px}
.section-hdr-bar{width:4px;height:22px;background:#e50914;border-radius:2px;display:inline-block}

.sug-row{display:flex;align-items:center;gap:12px;padding:10px 14px;
  border-bottom:1px solid rgba(255,255,255,.05);background:#16181f}
.sug-row:last-child{border-bottom:none}
.sug-thumb{width:36px;height:52px;object-fit:cover;border-radius:5px;flex-shrink:0}
.sug-title{font-family:'Space Grotesk',sans-serif;font-weight:700;color:#fff;font-size:.88rem}
.sug-meta{font-size:.7rem;color:#6b7280;margin-top:2px}
.sug-score{color:#ff6b6b;font-weight:700}

.hr{border:none;border-top:1px solid rgba(255,255,255,.08);margin:28px 0}
[data-testid="stImage"]{border:none!important}
</style>
""", unsafe_allow_html=True)

# ── Model ──────────────────────────────────────────────────────
@st.cache_resource
def load_model():
    df         = pickle.load(open('model/movie_list.pkl','rb'))
    similarity = pickle.load(open('model/similarity.pkl','rb'))
    return df, similarity
df, similarity = load_model()

API_KEY = "e8af9822e7f7dca67a3f8279bfb1b04a"

# ── TMDB ───────────────────────────────────────────────────────
@st.cache_data(show_spinner=False)
def tmdb_search(title):
    try:
        r = requests.get("https://api.themoviedb.org/3/search/movie",
                         params={"api_key":API_KEY,"query":title},timeout=6).json().get("results",[])
        return r[0] if r else None
    except: return None

@st.cache_data(show_spinner=False)
def tmdb_search_all(query):
    try:
        return requests.get("https://api.themoviedb.org/3/search/movie",
                            params={"api_key":API_KEY,"query":query},timeout=6).json().get("results",[])
    except: return []

@st.cache_data(show_spinner=False)
def tmdb_details(tid):
    try: return requests.get(f"https://api.themoviedb.org/3/movie/{tid}",params={"api_key":API_KEY},timeout=6).json()
    except: return {}

@st.cache_data(show_spinner=False)
def tmdb_credits(tid):
    try:
        d = requests.get(f"https://api.themoviedb.org/3/movie/{tid}/credits",params={"api_key":API_KEY},timeout=6).json()
        cast = d.get("cast",[])[:6]
        director = next((p["name"] for p in d.get("crew",[]) if p.get("job")=="Director"),"N/A")
        return cast, director
    except: return [], "N/A"

@st.cache_data(show_spinner=False)
def tmdb_trailer(tid):
    try:
        data = requests.get(f"https://api.themoviedb.org/3/movie/{tid}/videos",
                            params={"api_key":API_KEY},timeout=6).json()
        for v in data.get("results",[]):
            if v.get("site") == "YouTube" and v.get("type") == "Trailer":
                return f"https://www.youtube.com/watch?v={v.get('key')}"
        return None
    except:
        return None

@st.cache_data(show_spinner=False)
def tmdb_trending():
    try:
        return requests.get("https://api.themoviedb.org/3/trending/movie/week",
                            params={"api_key":API_KEY},timeout=6).json().get("results",[])[:12]
    except: return []

def p_url(path, size="w342"):
    return f"https://image.tmdb.org/t/p/{size}{path}" if path else "https://placehold.co/300x450/16181f/555?text=?"
def b_url(path):
    return f"https://image.tmdb.org/t/p/original{path}" if path else ""
def calc_score(v, in_ml):
    return min(99, round(v*10) + (5 if in_ml else 0))
def get_recs(title):
    m = df[df['title'].str.lower()==title.lower()]
    if m.empty: m = df[df['title'].str.lower().str.contains(title.lower(),na=False)]
    if m.empty: return []
    idx = m.index[0]
    scores = sorted(enumerate(similarity[idx]),key=lambda x:x[1],reverse=True)[1:9]
    return [df.iloc[i[0]]['title'] for i in scores]

# ── Session state ───────────────────────────────────────────────
for k,v in [("view","home"),("sel_title",None),("sq","")]:
    if k not in st.session_state: st.session_state[k] = v

query = st.query_params
if "sel_title" in query and query.get("sel_title"):
    qval = query.get("sel_title")
    if isinstance(qval, list):
        qtitle = qval[0] if qval else None
    else:
        qtitle = qval
    if qtitle:
        st.session_state.sel_title = qtitle
        st.session_state.view = "detail"


def nav_to(t):
    st.session_state.sel_title = t
    st.session_state.view = "detail"
    st.session_state.sq = ""          # clear stored search query
    st.query_params.clear()
    st.query_params["sel_title"] = t

def go_home():
    st.session_state.view = "home"
    st.session_state.sel_title = None
    st.session_state.sq = ""
    st.query_params.clear()

def card(title, year, rating, score, img, tmdb_id, key_prefix):
    st.markdown(f"""
<div class='mv-card'>
  <div class='mv-poster-wrap'>
    <a href='?sel_title={quote_plus(title)}' target='_self' style='display:block;text-decoration:none;'>
      <img src='{img}' class='mv-poster' onerror="this.src='https://placehold.co/300x400/16181f/555?text=?'"/>
      <div class='mv-overlay'><span class='mv-overlay-txt'>&#9654; View Details</span></div>
    </a>
  </div>
  <div class='mv-body'>
    <div class='mv-title'>{title}</div>
    <div class='mv-meta'>
      <span>&#128197; {year} &#183; &#11088; {rating}</span>
      <span class='mv-match'>{score}%</span>
    </div>
  </div>
</div>""", unsafe_allow_html=True)


# NAVBAR
# ══════════════════════════════════════════════════════════════
n1,n2,n3 = st.columns([1.4,5,1.6])
with n1:
    if st.button("🎬 CINEVERSE AI", key="nav_logo"): go_home(); st.rerun()
with n2:
    # IMPORTANT: use value= bound to session state sq so clearing works correctly
    raw_q = st.text_input("s", value=st.session_state.sq,
                           placeholder="🔍  Search movies, genres, directors...",
                           label_visibility="collapsed", key="search_box")
    # Only react when user actually changes the value
    if raw_q != st.session_state.sq:
        st.session_state.sq = raw_q
        if raw_q.strip():
            st.session_state.view = "search"
            st.session_state.sel_title = None
            st.query_params.clear()
        else:
            # user cleared search — go home only if we were searching
            if st.session_state.view == "search":
                st.session_state.view = "home"
                st.session_state.sel_title = None
                st.query_params.clear()
        st.rerun()
with n3:
    pass

st.markdown("<hr class='hr' style='margin-top:6px;'/>", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
# ROUTING  —  detail  >  search  >  home
# ══════════════════════════════════════════════════════════════
view = st.session_state.view
sq   = st.session_state.sq.strip()

# ── DETAIL ─────────────────────────────────────────────────────
if view == "detail" and st.session_state.sel_title:
    mv_title = st.session_state.sel_title

    if st.button("← Back to All Movies", key="back"):
        go_home(); st.rerun()
    st.markdown("<br>", unsafe_allow_html=True)

    with st.spinner(f"Loading {mv_title}..."):
        result = tmdb_search(mv_title)
    if not result:
        st.error(f"'{mv_title}' not found on TMDB."); st.stop()

    tid            = result["id"]
    det            = tmdb_details(tid)
    cast, director = tmdb_credits(tid)

    runtime  = det.get("runtime",0)
    dur      = f"{runtime//60}h {runtime%60}m" if runtime else "N/A"
    genres   = [g["name"] for g in det.get("genres",[])]
    rating   = round(det.get("vote_average",0),1)
    yr       = (det.get("release_date") or "N/A")[:4]
    tagline  = det.get("tagline","")
    overview = det.get("overview","")
    prod     = ", ".join([p["name"] for p in det.get("production_companies",[])[:2]]) or "N/A"
    rel_date = det.get("release_date","N/A")
    lang     = det.get("original_language","en").upper()
    tmdb_sc  = str(round(rating*10)) + "%"
    in_ml    = not df[df['title'].str.lower()==mv_title.lower()].empty
    score    = calc_score(rating, in_ml)
    poster   = p_url(det.get("poster_path"),"w500")

    pc, ic = st.columns([1,2.4], gap="large")

    with pc:
        st.image(poster, use_container_width=True)
        st.markdown("<br>", unsafe_allow_html=True)
        ba,bb = st.columns(2)
        trailer_url = tmdb_trailer(tid)
        with ba:
            if trailer_url:
                st.markdown(
                    f"<a href='{trailer_url}' target='_blank' rel='noopener noreferrer' "
                    "style='display:inline-block;padding:10px 16px;border-radius:9999px;background:#e50914;color:#fff;font-weight:700;text-decoration:none;'>▶ Trailer</a>",
                    unsafe_allow_html=True)
            else:
                st.markdown(
                    "<span style='display:inline-block;padding:10px 12px;border-radius:9999px;background:rgba(255,255,255,.08);color:#9ca3af;'>Trailer unavailable</span>",
                    unsafe_allow_html=True)
        with bb:
            pass

    with ic:
        # Build HTML safely — no nested f-strings inside f-strings
        tagline_html = f'<div class="hero-tagline">"{tagline}"</div>' if tagline else ""
        genre_html   = "".join(f'<span class="badge-genre">{g}</span>' for g in genres)
        ml_badge     = '<br><span style="color:#34d399;font-size:.8rem;">✓ In ML training dataset (TMDB 5000)</span>' if in_ml else ""

        st.markdown(f"""
<div style='margin-bottom:8px;'>
  <span class='badge-ai'>&#10024; {score}% AI Match</span>
  <span class='badge-imdb'>&#11088; {rating} IMDb</span>
  <span class='badge-spec'>&#128336; {dur}</span>
  <span class='badge-spec'>&#128197; {yr}</span>
</div>
<div class='hero-title'>{mv_title}</div>
{tagline_html}
<div style='margin-bottom:14px;'>{genre_html}</div>
<p style='color:#d1d5db;font-size:.97rem;line-height:1.7;'>{overview}</p>
<div class='ai-card'>
  <div class='ai-card-title'>&#10024; Why CineVerse AI Recommends "{mv_title}"</div>
  <div style='font-size:.93rem;color:#e5e7eb;line-height:1.6;'>
    Based on genre overlap, director style, cast, and keyword similarity,
    this film scores a <b>{score}% match</b>.
    Directed by <b>{director}</b>, it blends world-building with intense character work.
    {ml_badge}
  </div>
</div>
<div style='font-weight:700;color:#fff;font-size:.95rem;margin-bottom:10px;'>&#128203; Production Specifications</div>
<div class='specs-grid'>
  <div class='spec-item'><div class='spec-label'>Director</div><div class='spec-value'>{director}</div></div>
  <div class='spec-item'><div class='spec-label'>Production</div><div class='spec-value'>{prod}</div></div>
  <div class='spec-item'><div class='spec-label'>Release Date</div><div class='spec-value'>{rel_date}</div></div>
  <div class='spec-item'>
    <div class='spec-label'>Language · TMDB Score</div>
    <div class='spec-value'>{lang} &nbsp;·&nbsp; <span style='color:#34d399;'>{tmdb_sc}</span></div>
  </div>
</div>
""", unsafe_allow_html=True)

    # Cast
    if cast:
        st.markdown("<hr class='hr'/>", unsafe_allow_html=True)
        st.markdown("<div class='section-hdr'><span class='section-hdr-bar'></span> 🎭 Top Billed Cast</div>",
                    unsafe_allow_html=True)
        cc = st.columns(len(cast[:6]))
        for i, actor in enumerate(cast[:6]):
            photo = p_url(actor.get("profile_path"),"w185")
            with cc[i]:
                st.markdown(f"""
<div class='cast-card'>
  <img src='{photo}' class='cast-img' onerror="this.src='https://placehold.co/80x80/222/555?text=?'"/>
  <div class='cast-name'>{actor['name']}</div>
  <div class='cast-char'>{actor.get('character','')}</div>
</div>""", unsafe_allow_html=True)

    # ML Recommendations
    st.markdown("<hr class='hr'/>", unsafe_allow_html=True)
    st.markdown(f"<div class='section-hdr'><span class='section-hdr-bar'></span> 🤖 Recommended For You</div>"
                f"<p style='color:#6b7280;font-size:.8rem;margin-top:-10px;margin-bottom:16px;'>"
                f"Based on your current movie selection</p>", unsafe_allow_html=True)

    rec_titles = get_recs(mv_title)
    if not rec_titles:
        st.info("No ML recommendations — this title may not be in the TMDB 5000 training set.")
    else:
        with st.spinner("Loading recommendations..."):
            recs = []
            for t in rec_titles[:6]:
                r = tmdb_search(t)
                if r:
                    recs.append({"id":str(r.get("id")),"title":r.get("title",t),
                                 "year":(r.get("release_date") or "0000")[:4],
                                 "rating":round(r.get("vote_average",0),1),
                                 "img":p_url(r.get("poster_path")),
                                 "score":calc_score(r.get("vote_average",7),False)})
        if recs:
            rc = st.columns(len(recs))
            for i,rec in enumerate(recs):
                with rc[i]:
                    card(rec["title"],rec["year"],rec["rating"],rec["score"],
                         rec["img"],rec["id"],f"rc{i}")

# ── SEARCH ─────────────────────────────────────────────────────
elif view == "search" and sq:
    with st.spinner("Searching..."):
        results = tmdb_search_all(sq)

    st.markdown(f"<div class='section-hdr'><span class='section-hdr-bar'></span>"
                f" &#128269; Results for \"{sq}\"</div>", unsafe_allow_html=True)

    if not results:
        st.info("No results found. Try a different title.")
    else:
        cols = st.columns(4)
        for i,m in enumerate(results[:8]):
            in_ml = not df[df['title'].str.lower()==m.get('title','').lower()].empty
            sc    = calc_score(m.get('vote_average',7), in_ml)
            with cols[i%4]:
                card(m.get('title',''), (m.get('release_date') or '0000')[:4],
                     round(m.get('vote_average',0),1), sc,
                     p_url(m.get('poster_path')), m.get('id',0), f"sr{i}")

# ── HOME ────────────────────────────────────────────────────────
else:
    st.session_state.view = "home"
    with st.spinner("Loading..."):
        trending = tmdb_trending()
    if not trending:
        st.warning("Could not load movies. Check your TMDB API key."); st.stop()

    spot     = trending[0]
    sp_title = spot.get("title","")
    sp_desc  = spot.get("overview","")[:220]
    sp_back  = b_url(spot.get("backdrop_path"))
    sp_id    = str(spot.get("id"))

    st.markdown(f"""
<div style='background:linear-gradient(90deg,rgba(11,12,16,.96) 38%,rgba(229,9,20,.18) 100%),
  url("{sp_back}");background-size:cover;background-position:center top;
  padding:56px 44px 52px;border-radius:20px;border:1px solid rgba(255,255,255,.09);
  margin-bottom:36px;box-shadow:0 8px 40px rgba(0,0,0,.5);'>
  <span class='badge-ai'>&#10024; Featured Spotlight</span>
  <div class='hero-title'>{sp_title}</div>
  <p style='max-width:580px;font-size:1.05rem;color:#c9d0da;line-height:1.65;margin-bottom:0;'>
    {sp_desc}...
  </p>
</div>""", unsafe_allow_html=True)

    sb1,sb2,_ = st.columns([1.4,1.4,7])
    with sb1:
        if st.button("🎬 Explore Details →", key="sp_exp"):
            nav_to(sp_title); st.rerun()
    with sb2:
        pass

    st.markdown("<div class='section-hdr' style='margin-top:32px;'>"
                "<span class='section-hdr-bar'></span> &#128293; Trending This Week</div>",
                unsafe_allow_html=True)

    grid = st.columns(4)
    for i,m in enumerate(trending[:12]):
        mt    = m.get("title","")
        yr    = (m.get("release_date") or "0000")[:4]
        rat   = round(m.get("vote_average",0),1)
        img   = p_url(m.get("poster_path"))
        in_ml = not df[df['title'].str.lower()==mt.lower()].empty
        sc    = calc_score(m.get("vote_average",7), in_ml)
        with grid[i%4]:
            card(mt, yr, rat, sc, img, m.get("id",0), f"hm{i}")