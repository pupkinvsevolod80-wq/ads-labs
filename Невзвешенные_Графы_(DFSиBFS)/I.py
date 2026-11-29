n = int(input())
x1, y1 = map(int, input().split())
x2, y2 = map(int, input().split())

x1 -= 1
y1 -= 1
x2 -= 1
y2 -= 1

moves = [(-2, -1), (-2, 1), (-1, -2), (-1, 2),
         (1, -2), (1, 2), (2, -1), (2, 1)]

adj = [[[] for _ in range(n)] for _ in range(n)]
for i in range(n):
    for j in range(n):
        for dx, dy in moves:
            ni, nj = i + dx, j + dy
            if 0 <= ni < n and 0 <= nj < n:
                adj[i][j].append((ni, nj))

dist = [[-1] * n for _ in range(n)]
parent = [[None] * n for _ in range(n)]

dist[x1][y1] = 0
queue = [(x1, y1)]

while queue:
    vx, vy = queue.pop(0)
    for ux, uy in adj[vx][vy]:
        if dist[ux][uy] == -1:
            dist[ux][uy] = dist[vx][vy] + 1
            parent[ux][uy] = (vx, vy)
            queue.append((ux, uy))

print(dist[x2][y2])

path = []
curr = (x2, y2)
while curr is not None:
    path.append((curr[0] + 1, curr[1] + 1))
    curr = parent[curr[0]][curr[1]]
path.reverse()

for x, y in path:
    print(x, y)