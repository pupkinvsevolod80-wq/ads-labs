INF = float('inf')


def floyd_warshall(graph, N):
    dist = [[INF] * N for _ in range(N)]
    for i in range(N):
        for j in range(N):
            if graph[i][j] != -1:
                dist[i][j] = graph[i][j]
            if i == j:
                dist[i][j] = 0

    for k in range(N):
        for i in range(N):
            for j in range(N):
                if dist[i][k] != INF and dist[k][j] != INF:
                    dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
    return dist


N, M = map(int, input().split())
graph = [[-1] * N for _ in range(N)]
for i in range(N):
    graph[i][i] = 0

for _ in range(M):
    s, e, l = map(int, input().split())
    s -= 1
    e -= 1
    if graph[s][e] == -1 or l < graph[s][e]:
        graph[s][e] = l
        graph[e][s] = l

dist = floyd_warshall(graph, N)

best_building = 0
min_max_dist = INF
for i in range(N):
    cur_max = max(dist[i])
    if cur_max < min_max_dist:
        min_max_dist = cur_max
        best_building = i

print(best_building + 1)