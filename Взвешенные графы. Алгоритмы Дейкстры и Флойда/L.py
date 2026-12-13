import sys

NEG_INF = -float('inf')


def floyd_warshall(dist, pred, n):
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] != NEG_INF and dist[k][j] != NEG_INF:
                    if dist[i][j] < dist[i][k] + dist[k][j]:
                        dist[i][j] = dist[i][k] + dist[k][j]
                        pred[i][j] = pred[k][j]


data = list(map(int, sys.stdin.read().split()))
n, m, k = data[0], data[1], data[2]

dist = [[NEG_INF] * n for _ in range(n)]
pred = [[-1] * n for _ in range(n)]
edge_num = [[-1] * n for _ in range(n)]

for i in range(n):
    dist[i][i] = 0

idx = 3
for flight in range(1, m + 1):
    b = data[idx] - 1
    e = data[idx + 1] - 1
    w = data[idx + 2]
    idx += 3
    if dist[b][e] < w:
        dist[b][e] = w
        if b != e:
            pred[b][e] = b
            edge_num[b][e] = flight

concerts = [x - 1 for x in data[idx:idx + k]]

floyd_warshall(dist, pred, n)

infinitely_kind = False
for t in range(k - 1):
    start = concerts[t]
    finish = concerts[t + 1]
    for mid in range(n):
        if dist[mid][mid] > 0 and dist[start][mid] != NEG_INF and dist[mid][finish] != NEG_INF:
            infinitely_kind = True
            break
    if infinitely_kind:
        break

if infinitely_kind:
    print('infinitely kind')
else:
    ans = []
    for t in range(k - 1):
        start = concerts[t]
        finish = concerts[t + 1]
        leg = []
        v = finish
        while v != start:
            u = pred[start][v]
            leg.append(edge_num[u][v])
            v = u
        ans.extend(leg[::-1])