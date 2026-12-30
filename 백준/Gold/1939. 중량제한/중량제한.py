import heapq
from collections import defaultdict

n, m = map(int, input().split())
route = defaultdict(set)
weight = defaultdict(int)
for _ in range(m):
	a, b, c = map(int, input().split())
	route[a].add(b)
	route[b].add(a)
	weight[(a, b)] = max(c, weight[(a, b)])
	weight[(b, a)] = max(c, weight[(b, a)])
	
start, end = map(int, input().split())

heap = []
heapq.heappush(heap, [-1e20, start])
visited = [0 for _ in range(n + 1)]
visited[start] = 1e20
while True:
	w, node = heapq.heappop(heap)
	w *= -1
	if node == end:
		break
	for next_node in route[node]:
		if visited[next_node] < min(visited[node], weight[(node, next_node)]):
			visited[next_node] = min(visited[node], weight[(node, next_node)])
			heapq.heappush(heap, [-visited[next_node], next_node])
		
print(visited[end])