import heapq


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
        for neighbor, weight in graph[cur_vertex].items():
            d = cur_dist + weight
            if d < dist[neighbor]:
                dist[neighbor] = d
                heapq.heappush(pq, (d, neighbor))
    return -1


N = int(input())
cost = list(map(int, input().split()))
M = int(input())

graph = {i: {} for i in range(1, N + 1)}
for _ in range(M):
    u, v = map(int, input().split())
    graph[u][v] = cost[u - 1]
    graph[v][u] = cost[v - 1]

print(dijkstra(graph, 1, N))