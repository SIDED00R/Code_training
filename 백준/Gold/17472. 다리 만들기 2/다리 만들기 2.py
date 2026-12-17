from collections import defaultdict
import heapq

n, m = map(int, input().split())
matrix = []
for _ in range(n):
	matrix.append(list(map(int, input().split())))
	
di = [0, 0, 1, -1]
dj = [1, -1, 0, 0]
idx = 1
for i in range(n):
	for j in range(m):
		if matrix[i][j] == 1:
			idx += 1
			matrix[i][j] = idx
			stack = [[i, j]]
			while stack:
				now_i, now_j = stack.pop()
				for k in range(4):
					ni = now_i + di[k]
					nj = now_j + dj[k]
					if 0 <= ni < n and 0 <= nj < m and matrix[ni][nj] == 1:
						matrix[ni][nj] = idx
						stack.append([ni, nj])
			
route = defaultdict(set)
weight = {}
for i in range(n):
	length = 0
	before = 0
	for j in range(m):
		if matrix[i][j] != 0:
			if before == 0:
				before = matrix[i][j]
				length = 0
			elif before == matrix[i][j]:
				length = 0
			else:
				if length >= 2:
					route[before].add(matrix[i][j])
					route[matrix[i][j]].add(before)
					if (before, matrix[i][j]) in weight:
						weight[(before, matrix[i][j])] = min(weight[(before, matrix[i][j])], length)
						weight[(matrix[i][j], before)] = min(weight[(matrix[i][j], before)], length)
					else:
						weight[(before, matrix[i][j])] = length
						weight[(matrix[i][j], before)] = length
				length = 0
				before = matrix[i][j]
		else:
			length += 1
				
for j in range(m):
	length = 0
	before = 0
	for i in range(n):
		if matrix[i][j] != 0:
			if before == 0:
				before = matrix[i][j]
				length = 0
			elif before == matrix[i][j]:
				length = 0
			else:
				if length >= 2:
					route[before].add(matrix[i][j])
					route[matrix[i][j]].add(before)
					if (before, matrix[i][j]) in weight:
						weight[(before, matrix[i][j])] = min(weight[(before, matrix[i][j])], length)
						weight[(matrix[i][j], before)] = min(weight[(matrix[i][j], before)], length)
					else:
						weight[(before, matrix[i][j])] = length
						weight[(matrix[i][j], before)] = length
				length = 0
				before = matrix[i][j]
		else:
			length += 1

visited = [False for _ in range(idx + 1)]
heap = []
visited[2] = True
for next_node in route[2]:
	heapq.heappush(heap, [weight[(2, next_node)], next_node])

answer = 0
while heap:
	w, now_node = heapq.heappop(heap)
	if not visited[now_node]:
		visited[now_node] = True
		answer += w
		for next_node in route[now_node]:
			heapq.heappush(heap, [weight[(now_node, next_node)], next_node])

find = True
for i in range(2, idx + 1):
	if not visited[i]:
		find = False
		
if find:
	print(answer)
else:
	print(-1)