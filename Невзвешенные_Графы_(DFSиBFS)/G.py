n, m = map(int, input().split())
a = [[0 for _ in range(n)] for _ in range(n)]

for _ in range(m):
    edge = list(map(int, input().split()))
    a[edge[0] - 1][edge[1] - 1] = 1
    a[edge[1] - 1][edge[0] - 1] = 1

visited = [False] * n

def dfs(v):
    visited[v] = True
    for i in range(n):
        if a[v][i] == 1 and not visited[i]:
            dfs(i)

dfs(0)

if m == n - 1 and visited.count(True) == n:
    print("YES")
else:
    print("NO")