import sys
input = sys.stdin.readline

MOD = 1000000007

fact = [1]
for i in range(1, 4000001):
	fact.append(fact[-1] * i % MOD)

inv_fact = [pow(fact[-1], MOD - 2, MOD)]
for i in range(4000000, 0, -1):
	inv_fact.append(inv_fact[-1] * i % MOD)
inv_fact = inv_fact[::-1]

m = int(input())
for _ in range(m):
	n, k = map(int, input().split())
	print(fact[n] * inv_fact[k] * inv_fact[n - k] % MOD)