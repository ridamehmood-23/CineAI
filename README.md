# CineAI — Movie Recommender

## Run
```
pip install -r requirements.txt
streamlit run app.py
```
Place `imdb_top_movies.csv` in the root folder alongside `app.py`.

## Project Structure
```
CineAI/
├── app.py                  # Entry point
├── requirements.txt
├── imdb_top_movies.csv     # Your dataset (place here)
│
├── core/                   # AI algorithms
│   ├── __init__.py
│   ├── csp.py              # Constraint Satisfaction Problem filter
│   ├── search.py           # BFS, DFS, A* search
│   ├── clustering.py       # K-Means clustering
│   └── ann.py              # ANN prediction + ranking
│
├── ui/                     # Streamlit UI components
│   ├── __init__.py
│   ├── styles.py           # All CSS styles
│   ├── sidebar.py          # Sidebar controls
│   └── main_view.py        # Main page layout & results
│
└── utils/                  # Helpers
    ├── __init__.py
    ├── data_loader.py      # CSV loading & parsing
    └── explainer.py        # Movie explanation text
```
