from collections import defaultdict
import math

n, m = map(int, input().split())
line = list(map(int, input().split()))

p_sum = [0]
dic = defaultdict(int)
dic[0] = 1
for num in line:
	now = (p_sum[-1] + num) % m
	p_sum.append(now)
	dic[now] += 1
	
answer = 0
for k, v in dic.items():
	answer += math.comb(v, 2)
	
print(answer)