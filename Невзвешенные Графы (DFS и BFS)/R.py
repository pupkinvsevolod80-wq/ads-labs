from sys import setrecursionlimit
setrecursionlimit(100000)
def dfs(x, y):
    visited[x][y] = True
    for dx, dy in moves:
        nx, ny = x + dx, y + dy
        if 0 <= nx < m and 0 <= ny < n and grid[nx][ny] == '#' and not visited[nx][ny]:
            dfs(nx, ny)


m, n = map(int, input().split())
grid = [input().strip() for _ in range(m)]

visited = [[False] * n for _ in range(m)]
moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]
count = 0

for i in range(m):
    for j in range(n):
        if grid[i][j] == '#' and not visited[i][j]:
            count += 1
            dfs(i, j)

print(count)