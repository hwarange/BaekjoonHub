n = int(input())

tree = [0] + [list(map(int, input().split())) for _ in range(n)]
dp = [0] + [[0]*(i+1) for i in range(n)]

dp[1] = tree[1]

for i in range(2, n+1):
    for j in range(len(tree[i])):
        if j == 0:
            dp[i][j] = dp[i-1][j] + tree[i][j]
            continue
        if j == len(tree[i])-1:
            dp[i][j] = dp[i-1][j-1] + tree[i][j]
            continue

        dp[i][j] = max(dp[i-1][j-1], dp[i-1][j]) + tree[i][j]

print(max(dp[n]))
