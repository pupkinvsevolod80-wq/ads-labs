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


N, s, t = map(int, input().split())
s -= 1
t -= 1
graph = []
for _ in range(N):
    graph.append(list(map(int, input().split())))

dist = floyd_warshall(graph, N)
print(dist[s][t] if dist[s][t] != INF else -1)