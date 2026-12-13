def floyd_warshall(graph, N):
    dist = [[float('inf')] * N for _ in range(N)]
    for i in range(N):
        for j in range(N):
            dist[i][j] = graph[i][j]
            if i == j:
                dist[i][j] = 0

    for k in range(N):
        for i in range(N):
            for j in range(N):
                dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
    return dist


N = int(input())
graph = []
for _ in range(N):
    graph.append(list(map(int, input().split())))

dist = floyd_warshall(graph, N)

has_neg_cycle = False
for i in range(N):
    if dist[i][i] < 0:
        has_neg_cycle = True
        break

if has_neg_cycle:
    print(-1)
else:
    ans = float('inf')
    for i in range(N):
        for j in range(N):
            if i != j and dist[i][j] < ans:
                ans = dist[i][j]
    print(ans)