import heapq
from collections import defaultdict

n, m = map(int, input().split())
matrix = []
heap = []
min_value = 1e10
max_value = -1
for i in range(n):
	line = sorted(map(int, input().split()))
	now = line[0]
	matrix.append(line)
	heapq.heappush(heap, [now, i, 0])
	min_value = min(min_value, now)
	max_value = max(max_value, now)
	
answer = max_value - min_value
while True:
	now, i, j = heapq.heappop(heap)
	if j + 1 < m:
		add = matrix[i][j + 1]
		heapq.heappush(heap, [add, i, j + 1])
		max_value = max(max_value, add)
	else:
		break
	min_value = heap[0][0]
	answer = min(answer, max_value - min_value)
	
print(answer)