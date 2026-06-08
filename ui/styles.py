import streamlit as st


def inject_styles():
    st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;500;600;700;800&family=DM+Sans:ital,wght@0,300;0,400;0,500;1,400&family=JetBrains+Mono:wght@400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background-color: #0a0a0a;
    color: #e2e8f0;
}
.stApp { background: #0a0a0a; }

section[data-testid="stSidebar"] {
    background: #111111 !important;
    border-right: 1px solid #2a2a2a !important;
}
section[data-testid="stSidebar"] * { color: #e2e8f0 !important; }
section[data-testid="stSidebar"] label {
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.68rem !important;
    letter-spacing: 1.5px !important;
    text-transform: uppercase !important;
    color: #555 !important;
}

.sidebar-logo {
    font-family: 'Syne', sans-serif;
    font-size: 1.4rem;
    font-weight: 800;
    color: #e2e8f0;
    letter-spacing: -0.5px;
    margin-bottom: 2px;
}
.sidebar-logo span { color: #7F77DD; }
.sidebar-tagline {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.62rem;
    color: #555;
    letter-spacing: 2px;
    text-transform: uppercase;
}
.field-label {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: #555;
    margin-bottom: 4px;
    margin-top: 6px;
}

div.stButton > button {
    background: #7F77DD !important;
    color: #ffffff !important;
    font-family: 'Syne', sans-serif !important;
    font-size: 0.72rem !important;
    font-weight: 700 !important;
    letter-spacing: 2px !important;
    text-transform: uppercase !important;
    border: none !important;
    border-radius: 8px !important;
    padding: 13px 20px !important;
    width: 100%;
    transition: all 0.2s !important;
    box-shadow: 0 2px 12px rgba(127,119,221,0.3) !important;
}
div.stButton > button:hover {
    background: #534AB7 !important;
    box-shadow: 0 4px 20px rgba(127,119,221,0.45) !important;
    transform: translateY(-1px);
}

div[data-baseweb="select"] > div {
    background: #1a1a1a !important;
    border-color: #2a2a2a !important;
    border-radius: 8px !important;
    color: #e2e8f0 !important;
}

.main-title {
    font-family: 'Syne', sans-serif;
    font-size: 2.8rem;
    font-weight: 800;
    color: #e2e8f0;
    letter-spacing: -1.5px;
    line-height: 1;
}
.main-title span { color: #7F77DD; }

.subtitle-row {
    display: flex;
    align-items: center;
    gap: 8px;
    margin-top: 8px;
}
.subtitle-dot {
    width: 5px; height: 5px;
    border-radius: 50%;
    background: #7F77DD;
    display: inline-block;
}
.subtitle-text {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.65rem;
    color: #aaa;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.pipeline-wrap { display: flex; gap: 5px; flex-wrap: wrap; }
.pip {
    background: #1a1a1a;
    border: 0.5px solid #2a2a2a;
    border-radius: 20px;
    padding: 4px 11px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.65rem;
    color: #555;
    display: inline-flex;
    align-items: center;
    gap: 5px;
}
.pip::before {
    content: '';
    display: inline-block;
    width: 5px; height: 5px;
    border-radius: 50%;
    background: #AFA9EC;
}

.stat-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 8px;
    margin: 8px 0;
}
.stat-box {
    background: #111111;
    border: 0.5px solid #2a2a2a;
    border-radius: 8px;
    padding: 12px 14px;
}
.stat-label {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.6rem;
    color: #555;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    margin-bottom: 4px;
}
.stat-val {
    font-family: 'Syne', sans-serif;
    font-size: 1.5rem;
    font-weight: 700;
    color: #e2e8f0;
    line-height: 1;
}
.stat-val.accent { color: #7F77DD; }

.movie-card {
    background: #111111;
    border: 0.5px solid #2a2a2a;
    border-radius: 12px;
    padding: 18px 20px;
    margin-bottom: 10px;
    display: grid;
    grid-template-columns: 1fr auto;
    grid-template-rows: auto auto;
    gap: 10px;
    position: relative;
    overflow: hidden;
    transition: box-shadow 0.2s, transform 0.2s;
}
.movie-card:hover {
    box-shadow: 0 4px 24px rgba(0,0,0,0.4);
    transform: translateY(-1px);
}
.card-accent-bar {
    position: absolute;
    top: 0; left: 0; bottom: 0;
    width: 3px;
    border-radius: 12px 0 0 12px;
}
.card-left { padding-left: 8px; }
.card-rank {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.65rem;
    font-weight: 500;
    color: #444;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 4px;
}
.card-title {
    font-family: 'Syne', sans-serif;
    font-size: 1.1rem;
    font-weight: 700;
    color: #e2e8f0;
    letter-spacing: -0.3px;
    margin-bottom: 5px;
    line-height: 1.2;
}
.card-meta {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.7rem;
    color: #555;
    display: flex;
    gap: 6px;
    align-items: center;
    margin-bottom: 8px;
}
.meta-sep { color: #333; }
.card-tags { display: flex; gap: 5px; flex-wrap: wrap; }
.tag {
    background: #1e1b3a;
    color: #a5b4fc;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.65rem;
    padding: 3px 8px;
    border-radius: 20px;
}
.tag-green { background: #0d2b22; color: #6ee7b7; }
.tag-gray  { background: #1a1a1a; color: #555; }

.card-right {
    display: flex;
    flex-direction: column;
    align-items: flex-end;
    gap: 2px;
}
.match-score {
    font-family: 'Syne', sans-serif;
    font-size: 2.1rem;
    font-weight: 800;
    color: #7F77DD;
    line-height: 1;
}
.match-score.excellent { color: #1D9E75; }
.match-label {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.58rem;
    color: #bbb;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    text-align: right;
}

.card-reason {
    grid-column: 1 / -1;
    background: #0a0a0a;
    border-radius: 6px;
    padding: 8px 12px 8px 28px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.68rem;
    color: #555;
    line-height: 1.7;
    position: relative;
}
.card-reason::before {
    content: '//';
    position: absolute;
    left: 10px;
    color: #7F77DD;
    font-weight: 500;
}

.log-box {
    background: #1c1c1e;
    border-radius: 10px;
    padding: 16px 18px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.7rem;
    color: #6b7280;
    max-height: 280px;
    overflow-y: auto;
    line-height: 1.9;
}
.log-box::-webkit-scrollbar { width: 4px; }
.log-box::-webkit-scrollbar-track { background: #2a2a2e; }
.log-box::-webkit-scrollbar-thumb { background: #7F77DD; border-radius: 2px; }
.log-step { color: #a5b4fc; }
.log-ok   { color: #6ee7b7; }
.log-info { color: #4b5563; }

div[data-testid="stMarkdownContainer"] h3 {
    font-family: 'Syne', sans-serif !important;
    font-size: 0.8rem !important;
    font-weight: 700 !important;
    color: #444 !important;
    text-transform: uppercase !important;
    letter-spacing: 2px !important;
}

hr { border-color: #2a2a2a !important; }

.welcome-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 12px;
    margin: 8px 0;
}
.welcome-card {
    background: #111111;
    border: 0.5px solid #2a2a2a;
    border-radius: 12px;
    padding: 24px 20px;
    text-align: center;
    transition: all 0.2s;
    position: relative;
    overflow: hidden;
}
.welcome-card:hover {
    box-shadow: 0 4px 20px rgba(0,0,0,0.4);
    transform: translateY(-2px);
}
.wc-icon { font-size: 1.6rem; margin-bottom: 12px; }
.wc-title {
    font-family: 'Syne', sans-serif;
    font-size: 0.9rem;
    font-weight: 700;
    color: #e2e8f0;
    letter-spacing: 0.5px;
    text-transform: uppercase;
    margin-bottom: 8px;
}
.wc-desc { font-size: 0.8rem; color: #555; line-height: 1.65; }

.hint-text {
    text-align: center;
    margin-top: 40px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.68rem;
    color: #ccc;
    letter-spacing: 2px;
    text-transform: uppercase;
}
.hint-text span { color: #7F77DD; }

.metric-pill {
    background: #111111;
    border: 0.5px solid #2a2a2a;
    border-radius: 6px;
    padding: 7px 12px;
    display: inline-block;
    margin: 3px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.68rem;
    color: #555;
}
.metric-pill span { color: #7F77DD; font-weight: 500; }

.results-section-label {
    font-family: 'Syne', sans-serif;
    font-size: 0.75rem;
    font-weight: 700;
    color: #444;
    text-transform: uppercase;
    letter-spacing: 2.5px;
    margin: 4px 0 12px;
}
</style>
""", unsafe_allow_html=True)
