from itertools import product
from collections import defaultdict
n = int(input())
weight = list(map(int, input().split()))
total = sum(weight)
route = defaultdict(list)
for i in range(n):
	line = list(map(int, input().split()))
	for num in line[1:]:
		route[i].append(num - 1)
	
answer = 1e10
for now_case in product(range(2), repeat = n):
	visited = [False for _ in range(n)]
	visited[0] = True
	sign = now_case[0]
	stack = [0]
	now_total = weight[0]
	while stack:
		now_node = stack.pop()
		for next_node in route[now_node]:
			if not visited[next_node]:
				visited[next_node] = True
				if now_case[next_node] == sign:
					stack.append(next_node)
					now_total += weight[next_node]
					
	other_sign = (sign + 1) % 2
	other_total = 0
	for idx, check in enumerate(now_case):
		if check == other_sign:
			other_total = weight[idx]
			stack = [idx]
			visited = [False for _ in range(n)]
			visited[idx] = True
			while stack:
				now_node = stack.pop()
				for next_node in route[now_node]:
					if not visited[next_node]:
						visited[next_node] = True
						if now_case[next_node] == other_sign:
							stack.append(next_node)
							other_total += weight[next_node]
							
	if now_total + other_total == total:
		answer = min(answer, abs(now_total - other_total))

if answer == 1e10:
	print(-1)
else:
	print(answer)