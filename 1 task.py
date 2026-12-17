#1

def count(start,a):
    if start==a:return 1
    if a<start:return 0
    return count(start+2,a)+count(start+1,a)
print(count(1,12))
#2
a = list(map(int, input().split()))

s = a[0]
mx = a[0]

for i in range(1, len(a)):
    s = max(a[i], s + a[i])
    mx = max(mx, s)

print(mx)
 #3
n = int(input())
dp = list(range(n + 1))

for i in range(3, n + 1):
    dp[i] = min(dp[i - 1], dp[i - 3]) + 1
    if i >= 4:
        dp[i] = min(dp[i], dp[i - 4] + 1)

print(dp[n])
#4
a = input()
b = input()
n = len(a)

dp = [[0] * (n + 1) for i in range(n + 1)]

for i in range(n + 1):
    dp[i][0] = i
    dp[0][i] = i

for i in range(1, n + 1):
    for j in range(1, n + 1):
        if a[i - 1] == b[j - 1]:
            dp[i][j] = dp[i - 1][j - 1]
        else:
            dp[i][j] = min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1]) + 1

print(dp[n][n])