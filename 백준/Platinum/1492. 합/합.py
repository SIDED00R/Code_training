import math
MOD = 1000000007

n, k = map(int, input().split())
stack = []
stack.append(n % MOD)
for i in range(1, k + 1):
	total = 0
	for j in range(i):
		total += math.comb(i + 1, j) * stack[j] % MOD
	total %= MOD
	stack.append((pow(1 + n, i + 1, MOD) - 1 - total) * pow(math.comb(i + 1, 1), -1, MOD) % MOD)
	
print(stack[-1])