import heapq
from math import inf


def dijkstra(graph: dict, start):
    dist = {v: inf for v in graph}
    dist[start] = 0
    prev = {start: None}
    pq = [(0, start)]

    while pq:
        d, v = heapq.heappop(pq)
        if d != dist[v]:
            continue
        for to, w in graph[v]:
            nd = d + w
            if nd < dist.get(to, inf):
                dist[to] = nd
                prev[to] = v
                heapq.heappush(pq, (nd, to))
    return dist, prev


if __name__ == "__main__":
    G = {
        "A": [("B", 2), ("C", 5)],
        "B": [("A", 2), ("C", 1), ("D", 4)],
        "C": [("A", 5), ("B", 1), ("D", 1)],
        "D": [("B", 4), ("C", 1)],
    }
    dist, _ = dijkstra(G, "A")
    print(dist)
