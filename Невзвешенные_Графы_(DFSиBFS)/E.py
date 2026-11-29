import sys
sys.setrecursionlimit(200000)
input = sys.stdin.readline

n, m = map(int, input().split())
adj = [[] for _ in range(n)]

for _ in range(m):
    edge = list(map(int, input().split()))
    adj[edge[0] - 1].append(edge[1] - 1)
    adj[edge[1] - 1].append(edge[0] - 1)

visited = [False] * n
components = []

def dfs(v, comp):
    visited[v] = True
    comp.append(v + 1)
    for u in adj[v]:
        if not visited[u]:
            dfs(u, comp)

for i in range(n):
    if not visited[i]:
        comp = []
        dfs(i, comp)
        components.append(comp)

print(len(components))
for comp in components:
    print(len(comp))
    print(*comp)