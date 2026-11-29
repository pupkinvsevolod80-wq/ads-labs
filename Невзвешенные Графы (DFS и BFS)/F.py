n = int(input())
u = [[int(i) for i in input().split()] for i in range(n)]

def dfs(v, start, visited):
    for j in range(n):
        if u[v][j] == 1:
            if j == start:
                return True
            if not visited[j]:
                visited[j] = True
                if dfs(j, start, visited):
                    return True
    return False

has_cycle = False
for i in range(n):
    visited = [False] * n
    if dfs(i, i, visited):
        has_cycle = True

if has_cycle:
    print(1)
else:
    print(0)