import copy 

n = int(input())
matrix = []
for _ in range(n):
	matrix.append(list(map(int, input().split())))

answer = 1
di = [0, 0, 1, -1]
dj = [1, -1, 0, 0]
for height in range(101):
	now_matrix = copy.deepcopy(matrix)
	now_count = 0
	for i in range(n):
		for j in range(n):
			if now_matrix[i][j] > height:
				now_count += 1
				stack = [[i, j]]
				now_matrix[i][j] = -1
				while stack:
					now_i, now_j = stack.pop()
					for idx in range(4):
						ni = now_i + di[idx]
						nj = now_j + dj[idx]
						if 0 <= ni < n and 0 <= nj < n and now_matrix[ni][nj] > height:
							now_matrix[ni][nj] = -1
							stack.append([ni, nj])
	answer = max(answer, now_count)
print(answer)	