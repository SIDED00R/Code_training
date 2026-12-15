n = int(input())
k = int(input())

front = 1
back = n ** 2
while front <= back:
	mid = (front + back) // 2
	total = 0
	for i in range(1, n + 1):
		total += min(n, mid // i)
	if total >= k:
		back = mid - 1
	else:
		front = mid + 1
print(front)