import os
import streamlit as st
from utils.data_loader import load_dataset


def render_sidebar():
    with st.sidebar:
        st.markdown('<div class="sidebar-logo">Cine<span>AI</span></div>', unsafe_allow_html=True)
        st.markdown('<div class="sidebar-tagline">Movie Recommender · AI 2002</div>', unsafe_allow_html=True)
        st.markdown("---")

        try:
            BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            csv_path = os.path.join(BASE_DIR, "imdb_top_movies.csv")
            all_movies = load_dataset(csv_path)

    
            genre_set = set()
            for m in all_movies:
                for g in m["genre"].split(","):
                    genre_set.add(g.strip())
            available_genres = sorted(genre_set)

        except Exception as e:
            all_movies = []
            available_genres = ["Drama", "Action", "Crime", "Comedy", "Adventure", "Sci-Fi", "Horror", "Thriller", "Biography", "Animation"]

        st.markdown('<div class="field-label">Preferred Genre</div>', unsafe_allow_html=True)
        genre = st.selectbox("", options=available_genres,
            index=available_genres.index("Drama") if "Drama" in available_genres else 0,
            label_visibility="collapsed")

        st.markdown('<div class="field-label">Released After</div>', unsafe_allow_html=True)
        min_year = st.slider("", min_value=1920, max_value=2024, value=1990, step=1, label_visibility="collapsed")

        st.markdown('<div class="field-label">Max Duration (minutes)</div>', unsafe_allow_html=True)
        max_duration = st.slider("", min_value=60, max_value=400, value=180, step=5, label_visibility="collapsed")

        st.markdown('<div class="field-label">Minimum IMDb Rating</div>', unsafe_allow_html=True)
        min_rating = st.slider("", min_value=1.0, max_value=10.0, value=7.0, step=0.1, label_visibility="collapsed")

        st.markdown('<div class="field-label">Recommendations</div>', unsafe_allow_html=True)
        top_n = st.selectbox("", options=[3, 5, 7, 10], index=1, label_visibility="collapsed")

        st.markdown("---")
        run_btn = st.button("Run Pipeline →")

    return {
        "all_movies"  : all_movies,
        "genre"       : genre,
        "min_year"    : min_year,
        "max_duration": max_duration,
        "min_rating"  : min_rating,
        "top_n"       : top_n,
        "run_btn"     : run_btn,
    }