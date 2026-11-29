n = int(input())
u = [[int(i) for i in input().split()] for i in range(n)]

istoki = []
stoki = []

for i in range(n):
    in_deg = 0
    for j in range(n):
        in_deg += u[j][i]
    if in_deg == 0:
        istoki.append(i + 1)

    out_deg = sum(u[i])
    if out_deg == 0:
        stoki.append(i + 1)

print(len(istoki))
for v in istoki:
    print(v)

print(len(stoki))
for v in stoki:
    print(v)