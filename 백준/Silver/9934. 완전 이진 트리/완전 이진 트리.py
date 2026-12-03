from collections import deque

k = int(input())
deepth = [[] for _ in range(k)]

line = list(map(int, input().split()))
q = deque([[line, k]])

while q:
	now, length = q.popleft()
	if length == 1:
		deepth[0].append(now[0])
		continue
	mid = 2 ** (length - 1) - 1
	deepth[length - 1].append(now[mid])
	q.append([now[:mid], length - 1])
	q.append([now[mid + 1:], length - 1])

while deepth:
	now = deepth.pop()
	print(" ".join(map(str, now)))