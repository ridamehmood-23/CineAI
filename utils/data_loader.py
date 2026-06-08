import streamlit as st
import pandas as pd


def parse_duration(duration_str):
    """Convert duration string like '142 min' or '2h 22m' to integer minutes."""
    if pd.isna(duration_str):
        return 0
    duration_str = str(duration_str).strip()
    if 'min' in duration_str:
        try:
            return int(duration_str.replace('min', '').strip())
        except:
            return 0
    if 'h' in duration_str:
        try:
            parts = duration_str.replace('m', '').split('h')
            hours = int(parts[0].strip()) if parts[0].strip() else 0
            mins = int(parts[1].strip()) if len(parts) > 1 and parts[1].strip() else 0
            return hours * 60 + mins
        except:
            return 0
    try:
        return int(duration_str)
    except:
        return 0


@st.cache_data
def load_dataset(filepath):
    df = pd.read_csv(filepath)  
    df.columns = [c.strip().lower() for c in df.columns]
    df['duration_mins'] = df['duration'].apply(parse_duration)
    df['primary_genre'] = df['genres'].apply(lambda g: str(g).split(',')[0].strip())
    df = df.dropna(subset=['year', 'rating'])
    df['year'] = df['year'].astype(int)
    df['rating'] = df['rating'].astype(float)

    movies = []
    for _, row in df.iterrows():
        movies.append({
            "title"      : row['title'],
            "genre"      : row['genres'],       
            "year"       : row['year'],
            "duration"   : row['duration_mins'],
            "rating"     : row['rating'],
            "description": row.get('description', ''),
        })
    return movies