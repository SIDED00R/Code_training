from collections import defaultdict

n = int(input())

prime = []
num = [False] * (int(1000000 ** 0.5) + 1)
for i in range(2, (int(1000000 ** 0.5) + 1)):
	if num[i] == False:
		prime.append(i)
		for j in range(i, (int(1000000 ** 0.5) + 1), i):
			num[j] = True
			
line = list(map(int, input().split()))
total = defaultdict(int)
score = {}
for idx, num in enumerate(line):
	now_score = defaultdict(int)
	for p in prime:
		while num % p == 0:
			total[p] += 1
			now_score[p] += 1
			num //= p
	if num != 1:
		total[num] += 1
		now_score[num] += 1
	score[idx] = now_score
		
answer = 1
answer_dic = defaultdict(int)
for k, v in total.items():
	mul = v // n
	answer *= k ** mul
	answer_dic[k] += mul

count = 0
for idx in range(n):
	now_dic = score[idx]
	for k, v in answer_dic.items():
		count += max(0, v - now_dic[k])
		
print(answer, count)