n, s = map(int, input().split())
u = [[int(i) for i in input().split()] for i in range(n)]

visited = [False] * n

def dfs(v):
    visited[v] = True
    for i in range(n):
        if u[v][i] == 1 and not visited[i]:
            dfs(i)

dfs(s - 1)
print(visited.count(True))