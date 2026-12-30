import heapq
import sys
input = sys.stdin.readline

n = int(input())
stack = []
heap = []
for _ in range(n):
	x, r = map(int, input().split())
	heapq.heappush(heap, [r * 2, x - r])
	
answer = 1
able_point = {}
while heap:
	length, start = heapq.heappop(heap)
	now_start = start
	count = 1
	while True:
		if now_start in able_point:
			now_start = able_point[now_start]
			if now_start == start + length:
				count += 1
				break
		else:
			break
	able_point[start] = start + length
	answer += count
		
print(answer)	