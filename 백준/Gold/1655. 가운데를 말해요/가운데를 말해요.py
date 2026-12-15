import heapq
import sys
input = sys.stdin.readline

n = int(input())
small_heap = []
big_heap = []
for _ in range(n):
	num = int(input())
	if not small_heap:
		heapq.heappush(small_heap, -num)
	else:
		if -small_heap[0] >= num:
			heapq.heappush(small_heap, -num)
		else:
			heapq.heappush(big_heap, num)
	
	while len(small_heap) < len(big_heap):
		out = heapq.heappop(big_heap)
		heapq.heappush(small_heap, -out)
	while len(small_heap) - len(big_heap) > 1:
		out = -heapq.heappop(small_heap)
		heapq.heappush(big_heap, out)
	if len(small_heap) == len(big_heap):
		print(min(-small_heap[0], big_heap[0]))
	else:
		print(-small_heap[0])