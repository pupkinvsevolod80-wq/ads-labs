INF = float('inf')


def floyd_warshall(graph, N):
    dist = [[INF] * N for _ in range(N)]
    for i in range(N):
        for j in range(N):
            if graph[i][j] == 1:
                dist[i][j] = 1
            if i == j:
                dist[i][j] = 0

    for k in range(N):
        for i in range(N):
            for j in range(N):
                if dist[i][k] != INF and dist[k][j] != INF:
                    dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
    return dist


N = int(input())
graph = []
for _ in range(N):
    graph.append(list(map(int, input().split())))

dist = floyd_warshall(graph, N)
for i in range(N):
    row = [1 if dist[i][j] != INF else 0 for j in range(N)]
    print(*row)