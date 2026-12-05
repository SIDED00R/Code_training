from collections import defaultdict
n = int(input())
dic = defaultdict(int)
for _ in range(n):
	file_name, file_type = input().split(".")
	dic[file_type] += 1
	
list_dic = sorted(dic)
for t in list_dic:
	v = dic[t]
	print(t, v)