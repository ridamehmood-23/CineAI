def explain(movie, prefs):
    r = []
    r.append(f"genre matches your preference ({movie['genre']})")
    r.append(f"released in {movie['year']} (min: {prefs['min_year']})")
    r.append(f"duration {movie['duration']} min (max: {prefs['max_duration']} min)")
    if movie["rating"] >= 8.5:
        r.append(f"IMDb {movie['rating']}/10 — excellent")
    elif movie["rating"] >= 8.0:
        r.append(f"IMDb {movie['rating']}/10 — great")
    else:
        r.append(f"IMDb {movie['rating']}/10 — good")
    return " · ".join(r)
