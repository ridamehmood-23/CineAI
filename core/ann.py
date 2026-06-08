import numpy as np
from core.clustering import normalise


def relu(x):
    return np.maximum(0, x)


def sigmoid(x):
    return 1 / (1 + np.exp(-np.clip(x, -500, 500)))


class TinyANN:
    def __init__(self):
        self.W1 = np.random.randn(3, 4) * 0.5
        self.b1 = np.random.randn(4) * 0.1
        self.W2 = np.random.randn(4, 1) * 0.5
        self.b2 = np.random.randn(1) * 0.1

    def predict(self, x):
        h = relu(x @ self.W1 + self.b1)
        o = sigmoid(h @ self.W2 + self.b2)
        return float(o[0]) * 10


def ann_predict(movies):
    if not movies:
        return movies
    net = TinyANN()
    years     = normalise([m["year"]     for m in movies])
    durations = normalise([m["duration"] for m in movies])
    ratings   = normalise([m["rating"]   for m in movies])
    for i, m in enumerate(movies):
        feat = np.array([years[i], durations[i], ratings[i]])
        m["predicted_rating"] = round(net.predict(feat), 2)
    return movies


def rank_movies(movies, top_n):
    for m in movies:
        m["match_score"] = round((m["rating"] + m["predicted_rating"]) / 2, 2)
    return sorted(movies, key=lambda m: m["match_score"], reverse=True)[:top_n]
