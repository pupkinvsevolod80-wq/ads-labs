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
        for neighbor, t_dep, t_arr in graph[cur_vertex]:
            if cur_dist <= t_dep and t_arr < dist[neighbor]:
                dist[neighbor] = t_arr
                heapq.heappush(pq, (t_arr, neighbor))
    return -1


N = int(input())
d, v = map(int, input().split())
R = int(input())

graph = {i: [] for i in range(1, N + 1)}
for _ in range(R):
    u, t_dep, w, t_arr = map(int, input().split())
    graph[u].append((w, t_dep, t_arr))

print(dijkstra(graph, d, v))
