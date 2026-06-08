import streamlit as st
from core.csp import csp_filter
from core.search import bfs_search, dfs_search, a_star_search, heuristic
from core.clustering import kmeans_cluster
from core.ann import ann_predict, rank_movies
from utils.explainer import explain


def render_welcome():
    st.markdown("""
    <div class="welcome-grid">
      <div class="welcome-card">
        <div class="wc-icon">🎯</div>
        <div class="wc-title">CSP Filtering</div>
        <div class="wc-desc">Hard constraints on genre, year, duration and rating instantly remove irrelevant movies.</div>
      </div>
      <div class="welcome-card">
        <div class="wc-icon">🔍</div>
        <div class="wc-title">AI Search</div>
        <div class="wc-desc">BFS, DFS and A* algorithms explore the movie space to surface the best candidates.</div>
      </div>
      <div class="welcome-card">
        <div class="wc-icon">🧠</div>
        <div class="wc-title">ML Prediction</div>
        <div class="wc-desc">K-Means clusters similar movies, then ANN predicts a personalised score for you.</div>
      </div>
    </div>
    <div class="hint-text">← Set your preferences and click <span>Run Pipeline</span></div>
    """, unsafe_allow_html=True)


def render_results(sidebar):
    all_movies   = sidebar["all_movies"]
    genre        = sidebar["genre"]
    min_year     = sidebar["min_year"]
    max_duration = sidebar["max_duration"]
    min_rating   = sidebar["min_rating"]
    top_n        = sidebar["top_n"]

    if not all_movies:
        st.error("Could not load imdb_top_movies.csv — make sure it's in the same folder as app.py")
        st.stop()

    prefs = {"genre": genre, "min_year": min_year, "max_duration": max_duration, "min_rating": min_rating}
    log = []

    with st.spinner("Step 1 — CSP filtering..."):
        candidates = csp_filter(all_movies, genre, min_year, max_duration, min_rating)
        log.append(f'<span class="log-step">[CSP]</span>    genre={genre}, year≥{min_year}, dur≤{max_duration}min, rating≥{min_rating}')
        log.append(f'<span class="log-ok">[CSP]</span>    {len(candidates)} / {len(all_movies)} movies passed all constraints')

    if not candidates:
        st.error("No movies matched. Try relaxing your filters.")
        st.info(f"Available genres: {', '.join(sorted(set(m['genre'] for m in all_movies)))}")
        st.stop()

    with st.spinner("Step 2 — BFS exploration..."):
        bfs_result = bfs_search(candidates)
        log.append(f'<span class="log-step">[BFS]</span>    Explored {len(bfs_result)} movies via Queue (FIFO)')

    with st.spinner("Step 3 — DFS exploration..."):
        dfs_result = dfs_search(candidates)
        log.append(f'<span class="log-step">[DFS]</span>    Explored {len(dfs_result)} movies via Stack (LIFO)')

    with st.spinner("Step 4 — A* search..."):
        a_star_result = a_star_search(candidates)
        log.append(f'<span class="log-step">[A*]</span>     Best-first by h(n) = 10 - rating')
        log.append(f'<span class="log-ok">[A*]</span>     Top: {a_star_result[0]["title"]} (h={heuristic(a_star_result[0])})')

    with st.spinner("Step 5 — K-Means clustering..."):
        k = min(3, len(a_star_result))
        clustered, k_used = kmeans_cluster(a_star_result, k=k)
        log.append(f'<span class="log-step">[K-Means]</span> Formed {k_used} clusters on year/duration/rating')
        log.append(f'<span class="log-ok">[K-Means]</span> Best cluster: {len(clustered)} similar movies')

    with st.spinner("Step 6 — ANN predictions..."):
        with_preds = ann_predict(clustered)
        log.append(f'<span class="log-step">[ANN]</span>    ReLU hidden(4) → Sigmoid output × 10')
        log.append(f'<span class="log-ok">[ANN]</span>    Predicted ratings for {len(with_preds)} movies')

    top_movies = rank_movies(with_preds, top_n)
    log.append(f'<span class="log-step">[RANK]</span>   match_score = (IMDb + ANN) / 2')
    log.append(f'<span class="log-ok">[DONE]</span>   Top {len(top_movies)} recommendations ready ✓')

    st.markdown(f"""
    <div class="stat-grid">
      <div class="stat-box"><div class="stat-label">Dataset</div><div class="stat-val">{len(all_movies)}</div></div>
      <div class="stat-box"><div class="stat-label">After CSP</div><div class="stat-val">{len(candidates)}</div></div>
      <div class="stat-box"><div class="stat-label">After K-Means</div><div class="stat-val">{len(clustered)}</div></div>
      <div class="stat-box"><div class="stat-label">Results</div><div class="stat-val accent">{len(top_movies)}</div></div>
    </div>
    """, unsafe_allow_html=True)

    col_log, col_stats = st.columns([3, 2])
    with col_log:
        st.markdown("### Execution Log")
        log_html = "<br>".join(f'<span class="log-info">$ </span>{l}' for l in log)
        st.markdown(f'<div class="log-box">{log_html}</div>', unsafe_allow_html=True)
    with col_stats:
        st.markdown("### Parameters")
        stats = [("Genre", genre), ("Years", f"{min_year}–2024"),
                 ("Max Duration", f"{max_duration} min"), ("Min Rating", f"{min_rating}/10")]
        st.markdown("".join(f'<div class="metric-pill">{k} <span>{v}</span></div>' for k, v in stats),
                    unsafe_allow_html=True)

    st.markdown("---")
    st.markdown(f'<div class="results-section-label">Top {len(top_movies)} Picks — {genre}</div>', unsafe_allow_html=True)

    accent_colors = ["#7F77DD", "#1D9E75", "#534AB7", "#D85A30", "#185FA5",
                     "#BA7517", "#993556", "#639922", "#A32D2D", "#0F6E56"]

    for rank, movie in enumerate(top_movies, 1):
        accent = accent_colors[(rank - 1) % len(accent_colors)]
        excellent = movie["match_score"] >= 8.5
        score_class = "excellent" if excellent else ""
        tag_class = "tag-green" if excellent else "tag"

        st.markdown(f"""
        <div class="movie-card">
          <div class="card-accent-bar" style="background:{accent}"></div>
          <div class="card-left">
            <div class="card-rank">#{rank:02d}</div>
            <div class="card-title">{movie['title']}</div>
            <div class="card-meta">
              <span>{movie['genre']}</span><span class="meta-sep">·</span>
              <span>{movie['year']}</span><span class="meta-sep">·</span>
              <span>{movie['duration']} min</span>
            </div>
            <div class="card-tags">
              <span class="{tag_class}">IMDb {movie['rating']}</span>
              <span class="tag">ANN {movie['predicted_rating']}</span>
              <span class="tag tag-gray">h(n) {heuristic(movie)}</span>
            </div>
          </div>
          <div class="card-right">
            <div class="match-score {score_class}">{movie['match_score']}</div>
            <div class="match-label">Match Score</div>
          </div>
          <div class="card-reason">{explain(movie, prefs)}</div>
        </div>
        """, unsafe_allow_html=True)


def render_main(sidebar):
    steps = ["CSP Filter", "BFS Search", "DFS Search", "A* Search", "K-Means", "ANN Predict", "Rank & Explain"]

    st.markdown('<div class="main-title">AI <span>Movie</span> Recommender</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="subtitle-row">
      <div class="subtitle-dot"></div>
      <div class="subtitle-text">Hybrid AI Pipeline · Semester Project · AI 2002</div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)

    pip_html = '<div class="pipeline-wrap">' + "".join(f'<span class="pip">{s}</span>' for s in steps) + '</div>'
    st.markdown(pip_html, unsafe_allow_html=True)
    st.markdown("---")

    if not sidebar["run_btn"]:
        render_welcome()
    else:
        render_results(sidebar)
