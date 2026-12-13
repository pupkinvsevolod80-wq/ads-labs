import heapq
import sys


def dijkstra(graph, start, end):
    dist = {node: float('inf') for node in graph}
    dist[start] = 0
    pq = [(0, start)]
    heapq.heapify(pq)
    while pq:
        cur_dist, cur_vertex = heapq.heappop(pq)
        if cur_vertex == end:
            return dist[end]
        if dist[cur_vertex] < cur_dist:
            continue
        for neighbor, t_dep, t_arr in graph[cur_vertex]:
            if cur_dist <= t_dep and t_arr < dist[neighbor]:
                dist[neighbor] = t_arr
                heapq.heappush(pq, (t_arr, neighbor))
    return -1


data = list(map(int, sys.stdin.read().split()))
N, E, M = data[0], data[1], data[2]
idx = 3

graph = {i: [] for i in range(1, N + 1)}
for _ in range(M):
    k = data[idx]
    idx += 1
    for j in range(k - 1):
        u = data[idx + 2 * j]
        t_dep = data[idx + 2 * j + 1]
        v = data[idx + 2 * j + 2]
        t_arr = data[idx + 2 * j + 3]
        graph[u].append((v, t_dep, t_arr))
    idx += 2 * k

print(dijkstra(graph, 1, E))