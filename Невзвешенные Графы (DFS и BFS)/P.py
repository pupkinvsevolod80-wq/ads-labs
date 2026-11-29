from collections import deque

INF = 10 ** 9

n, m = map(int, input().split())
grid = [[int(x) for x in input().split()] for _ in range(n)]

dist = [[INF] * m for _ in range(n)]
dist[0][0] = 0
q = deque([(0, 0)])

moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]

while q:
    x, y = q.popleft()
    for dx, dy in moves:
        nx, ny = x + dx, y + dy
        if (0 <= nx < n) and (0 <= ny < m) and grid[nx][ny] == 0 and dist[nx][ny] == INF:
            dist[nx][ny] = dist[x][y] + 1
            q.append((nx, ny))

if dist[n - 1][m - 1] == INF:
    print(-1)
else:
    print(dist[n - 1][m - 1])