def csp_filter(movies, genre, min_year, max_duration, min_rating):
    valid = []

    for m in movies:
        movie_genres = m["genre"].split(",") 
        movie_genres = [g.strip().lower() for g in movie_genres]

        if (genre.lower() in movie_genres and
                m["year"] >= min_year and
                m["duration"] <= max_duration and
                m["rating"] >= min_rating):
            valid.append(m)

    return valid