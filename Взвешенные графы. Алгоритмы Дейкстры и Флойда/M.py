import heapq
import sys


def dijkstra(graph, start, end, max_weight):
    dist = [float('inf')] * len(graph)
    dist[start] = 0
    pq = [(0, start)]
    while pq:
        cur_dist, cur_vertex = heapq.heappop(pq)
        if cur_vertex == end:
            return dist[end] <= 1440
        if dist[cur_vertex] < cur_dist:
            continue
        for neighbor, weight, limit in graph[cur_vertex]:
            if limit >= max_weight:
                d = cur_dist + weight
                if d < dist[neighbor]:
                    dist[neighbor] = d
                    heapq.heappush(pq, (d, neighbor))
    return False


data = list(map(int, sys.stdin.read().split()))
n, m = data[0], data[1]

graph = [[] for _ in range(n + 1)]
idx = 2
for _ in range(m):
    u = data[idx]
    v = data[idx + 1]
    t = data[idx + 2]
    w = data[idx + 3]
    idx += 4
    graph[u].append((v, t, w))
    graph[v].append((u, t, w))
del data

left = 0
right = 10000000
ans = 0

while left <= right:
    mid = (left + right) // 2
    total_weight = 3000000 + mid * 100
    if dijkstra(graph, 1, n, total_weight):
        ans = mid
        left = mid + 1
    else:
        right = mid - 1

print(ans)