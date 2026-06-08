import numpy as np


def normalise(vals):
    mn, mx = min(vals), max(vals)
    if mx == mn:
        return [0.5] * len(vals)
    return [(v - mn) / (mx - mn) for v in vals]


def euclidean(a, b):
    return float(np.sqrt(sum((x - y) ** 2 for x, y in zip(a, b))))


def kmeans_cluster(movies, k=3):
    if len(movies) < k:
        return movies, k
    years     = normalise([m["year"]     for m in movies])
    durations = normalise([m["duration"] for m in movies])
    ratings   = normalise([m["rating"]   for m in movies])
    features  = [[years[i], durations[i], ratings[i]] for i in range(len(movies))]
    idx       = np.random.choice(len(features), k, replace=False)
    centroids = [features[i] for i in idx]
    assignments = [0] * len(movies)
    for _ in range(20):
        new_asgn = [min(range(k), key=lambda c: euclidean(f, centroids[c])) for f in features]
        if new_asgn == assignments:
            break
        assignments = new_asgn
        for cid in range(k):
            mems = [features[i] for i, a in enumerate(assignments) if a == cid]
            if mems:
                centroids[cid] = [sum(m[j] for m in mems) / len(mems) for j in range(3)]
    for i, m in enumerate(movies):
        m["cluster"] = assignments[i]
    best_cluster = movies[0]["cluster"]
    similar = [m for m in movies if m["cluster"] == best_cluster]
    return similar, k
