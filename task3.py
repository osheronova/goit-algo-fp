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
        "S": [("A", 4), ("B", 1)],
        "A": [("C", 1)],
        "B": [("A", 2), ("C", 5), ("D", 8)],
        "C": [("D", 3), ("E", 2)],
        "D": [("E", 1)],
        "E": [],
    }
    dist, _ = dijkstra(G, "S")
    print(dist)
