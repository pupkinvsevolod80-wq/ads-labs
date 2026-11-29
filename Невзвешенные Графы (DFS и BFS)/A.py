n = int(input())
u = [[int(i) for i in input().split()] for i in range(n)]

flag = True
for i in range(n):
    if u[i][i] != 0:
        flag = False
    for j in range(i + 1, n):
        if u[i][j] != u[j][i]:
            flag = False

if flag:
    print("YES")
else:
    print("NO")
