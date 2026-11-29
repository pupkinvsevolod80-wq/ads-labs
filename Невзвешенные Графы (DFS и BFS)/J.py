import sys
input = sys.stdin.readline

n, m = map(int, input().split())
edges = []

for _ in range(m):
    edge = list(map(int, input().split()))
    edges.append(edge)

perm = list(map(int, input().split()))

pos = [0] * n
for i in range(n):
    pos[perm[i] - 1] = i

flag = True
for u, v in edges:
    if pos[u - 1] >= pos[v - 1]:
        flag = False

if flag:
    print("YES")
else:
    print("NO")