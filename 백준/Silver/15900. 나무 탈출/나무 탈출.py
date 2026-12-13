import sys
from collections import defaultdict
input = sys.stdin.readline

n = int(input())

route = defaultdict(list)
for _ in range(n - 1):
	a, b = map(int, input().split())
	route[a].append(b)
	route[b].append(a)
	
answer = 0
stack = [1]
visited = [-1 for _ in range(n + 1)]
visited[1] = 0
while stack:
	out = stack.pop()
	find = False
	for next_node in route[out]:
		if visited[next_node] == -1:
			find = True
			visited[next_node] = visited[out] + 1
			stack.append(next_node)
	if not find:
		answer += visited[out]
		
if answer % 2 == 0:
	print("No")
else:
	print("Yes")