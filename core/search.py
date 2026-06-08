from collections import deque


def bfs_search(movies):
    q, visited = deque(movies), []
    while q:
        visited.append(q.popleft())
    return visited


def dfs_search(movies):
    s, visited = list(movies), []
    while s:
        visited.append(s.pop())
    return visited


def heuristic(m):
    return round(10 - m["rating"], 2)


def a_star_search(movies):
    return sorted(movies, key=heuristic)
