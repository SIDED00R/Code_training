import sys
input = sys.stdin.readline

stack = []
n = int(input())
for _ in range(n):
	now = input()
	try:
		i, num = map(int, now.split())
	except:
		i = int(now)
	if i == 1:
		stack.append(num)
	elif i == 2:
		if stack:
			print(stack.pop())
		else:
			print(-1)
	elif i == 3:
		print(len(stack))
	elif i == 4:
		if stack:
			print(0)
		else:
			print(1)
	else:
		if stack:
			print(stack[-1])
		else:
			print(-1)