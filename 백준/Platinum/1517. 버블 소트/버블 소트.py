n = int(input())
line = list(map(int, input().split()))

rank = {num:i + 1 for i, num in enumerate(sorted(set(line)))}

answer = 0

weight = [0 for _ in range(n + 1)]
for count, num in enumerate(line):
	r = rank[num]
	i = r
	s = 0
	while i > 0:
		s += weight[i]
		i -= i & (-i)
	answer += count - s
	
	i = r
	while i <= n:
		weight[i] += 1
		i += i & (-i)
	
print(answer)