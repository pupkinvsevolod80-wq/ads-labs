import heapq
import sys

input = sys.stdin.readline
INF = 2009000999


def dijkstra(graph, start):
    dist = {node: INF for node in graph}
    dist[start] = 0
    pq = [(0, start)]
    heapq.heapify(pq)
    while pq:
        cur_dist, cur_vertex = heapq.heappop(pq)
        if dist[cur_vertex] < cur_dist:
            continue
        for neighbor, weight in graph[cur_vertex].items():
            d = cur_dist + weight
            if d < dist[neighbor]:
                dist[neighbor] = d
                heapq.heappush(pq, (d, neighbor))
    return dist


NUM = int(input())
for _ in range(NUM):
    N, M = map(int, input().split())
    graph = {i: {} for i in range(N)}
    for _ in range(M):
        s, f, w = map(int, input().split())
        if f not in graph[s] or w < graph[s][f]:
            graph[s][f] = w
            graph[f][s] = w
    start = int(input())
    print(*dijkstra(graph, start).values())