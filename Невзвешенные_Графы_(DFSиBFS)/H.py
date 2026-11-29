n = int(input())
u = [[int(i) for i in input().split()] for i in range(n)]
start, end = map(int, input().split())

start -= 1
end -= 1

dist = [-1] * n
parent = [-1] * n
dist[start] = 0
queue = [start]

while queue:
    v = queue.pop(0)
    for i in range(n):
        if u[v][i] == 1 and dist[i] == -1:
            dist[i] = dist[v] + 1
            parent[i] = v
            queue.append(i)

if dist[end] == -1:
    print(-1)
else:
    print(dist[end])
    if dist[end] > 0:
        path = []
        curr = end
        while curr != -1:
            path.append(curr + 1)
            curr = parent[curr]
        path.reverse()
        print(*path)