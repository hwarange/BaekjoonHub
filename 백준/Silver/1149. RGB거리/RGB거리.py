N = int(input())

house = [0] + [list(map(int, input().split())) for _ in range(N)]
dp = [0] + [[0, 0, 0] for _ in range(N)]

dp[1] = house[1]

for i in range(2, N+1):
    dp[i][0] = min(dp[i-1][1], dp[i-1][2]) + house[i][0]
    dp[i][1] = min(dp[i-1][0], dp[i-1][2]) + house[i][1]
    dp[i][2] = min(dp[i-1][0], dp[i-1][1]) + house[i][2]

print(min(dp[N]))