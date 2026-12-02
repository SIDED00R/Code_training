n, m = map(int, input().split())

matrix = []
for _ in range(n):
	line = list(map(int, input().split()))
	matrix.append(line)
	
di = [1, -1, 0, 0]
dj = [0, 0, 1, -1]

answer_count = 0
answer_area = 0
for i in range(n):
	for j in range(m):
		if matrix[i][j] == 1:
			answer_count += 1
			stack = [[i, j]]
			matrix[i][j] = 0
			area = 1
			while stack:
				now_i, now_j = stack.pop()
				for idx in range(4):
					ni = now_i + di[idx]
					nj = now_j + dj[idx]
					if 0 <= ni < n and 0 <= nj < m and matrix[ni][nj] == 1:
						stack.append([ni, nj])
						matrix[ni][nj] = 0
						area += 1
			answer_area = max(answer_area, area)
			
print(answer_count)
print(answer_area)