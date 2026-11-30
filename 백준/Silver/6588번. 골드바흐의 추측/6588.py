import sys
input = sys.stdin.readline

p = []
dic = {}
num = [0 for _ in range(1000001)]
for i in range(3, 1000000):
	if num[i] == 0:
		p.append(i)
		dic[i] = 1
		for j in range(i, 1000000, i):
			num[j] = 1
			
ans = [[] for _ in range(1000001)]
for i in range(6, 1000001, 2):
	for now_p in p:
		if i - now_p in dic:
			ans[i] = [now_p, i - now_p]
			break

while True:
	n = int(input())
	if n == 0:
		break
	front, back = ans[n]
	print(f"{n} = {front} + {back}")