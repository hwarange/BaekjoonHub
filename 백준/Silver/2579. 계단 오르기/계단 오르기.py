N = int(input())
stairs = [0]+[int(input()) for _ in range(N)]

dp = [0] * (N+1)

# dp[i]는 i번째 계단을 밟았을 때 최대의 값
# dp[1]은 첫번째 계단을 밟았을 때 최대의 값
dp[1] = stairs[1]

if N >= 2:
    dp[2] = dp[1] + stairs[2]


# 이전 계단을 밟은 경우와 이전 계단을 안 밟은 경우
for i in range(3, N+1):
    dp[i] = max(stairs[i-1] + dp[i-3], dp[i-2]) + stairs[i]    

print(dp[N])
