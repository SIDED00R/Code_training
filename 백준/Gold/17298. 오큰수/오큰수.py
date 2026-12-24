import sys
input = sys.stdin.readline

n = int(input())
line = list(map(int, input().split()))[::-1]

answer = []
stack = []

for num in line:
	while stack:
		if stack[-1] <= num:
			stack.pop()
		else:
			break
	if not stack:
		stack.append(num)
		answer.append(-1)
	else:
		answer.append(stack[-1])
		stack.append(num)
for i in answer[::-1]:
	print(i, end = " ")