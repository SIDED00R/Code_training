from itertools import combinations

n = int(input())
line = sorted(map(int, input().split()))
answer = 1e10

for now_case in combinations(range(n), 2):
	a, b = now_case
	base_sum = line[a] + line[b]
	front = a + 1
	back = b - 1
	while front < back:
		now_sum = line[front] + line[back]
		answer = min(answer, abs(base_sum - now_sum))
		if base_sum < now_sum:
			back -= 1
		else:
			front += 1
		
print(answer)