# 포도주 잔의 개수 n
n = int(input())

wine = [0] + [int(input()) for _ in range(n)]
dp = [0] * (n+1)

dp[1] = wine[1]

if n >= 2:
    dp[2] = dp[1] + wine[2]

for i in range(3, n+1):
    # 계단 오르기처럼 이전 잔을 마신경우, 이전 잔을 안 마신 경우 
    dp[i] = max(wine[i-1] + dp[i-3], dp[i-2]) + wine[i]
    
    # i번째 잔을 반드시 마실필요가 없어서 i번째 잔을 안 마신경우도 비교
    dp[i] = max(dp[i], dp[i-1])

print(max(dp))