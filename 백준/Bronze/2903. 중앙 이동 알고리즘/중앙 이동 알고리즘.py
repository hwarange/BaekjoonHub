n = int(input())

start = 2

for i in range(n):
    start += (start-1)

print(start**2)