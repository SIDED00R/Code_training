def is_p(p):
	for num in range(2, int(p ** 0.5) + 1):
		if p % num == 0:
			return False
	return True

n = int(input())
p_list = [2, 3, 5, 7]
for _ in range(n - 1):
	next_p_list = []
	for p in p_list:
		for add in [1,3,5,7,9]:
			if is_p(p * 10 + add):
				next_p_list.append(p * 10 + add)
	p_list = next_p_list[:]
		
for p in sorted(p_list):
	print(p)