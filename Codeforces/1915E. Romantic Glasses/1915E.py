import sys
import random
input = sys.stdin.readline

RAND = random.getrandbits(62)

t = int(input())
for _ in range(t):
	n = int(input())
	line = list(map(int, input().split()))
	seen = {0 ^ RAND}
	now_sum = 0
	find = False
	for idx, num in enumerate(line):
		if idx % 2 == 0:
			now_sum -= num
		else:
			now_sum += num
		if (now_sum ^ RAND) in seen:
			find = True
			break
		seen.add(now_sum ^ RAND)
	
	if find:
		print("YES")
	else:
		print("NO")