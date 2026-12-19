import sys
input = sys.stdin.readline

def is_prime(p):
	d = p - 1
	r = 0
	while d % 2 == 0:
		d //= 2
		r += 1
	
	for a in [2, 3, 5, 7, 11, 13]:
		if a >= p:
			continue
		left = pow(a, d, p)
		find = False
		if left in [1, p - 1]:
			continue
		for _ in range(r):
			left = left ** 2 % p
			if left == p - 1:
				find = True
			if left in [1, p - 1]:
				break
		if not find:
			return False
	return True

n = int(input())
answer = 0
for _ in range(n):
	if is_prime(2 * int(input()) + 1):
		answer += 1
		
print(answer)

	