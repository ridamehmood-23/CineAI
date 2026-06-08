import numpy as np
import streamlit as st

np.random.seed(42)

st.set_page_config(
    page_title="CineAI — Movie Recommender",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded",
)

from ui.styles import inject_styles
from ui.sidebar import render_sidebar
from ui.main_view import render_main

inject_styles()
render_main(render_sidebar())
