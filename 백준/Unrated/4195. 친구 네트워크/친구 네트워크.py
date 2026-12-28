def find(a):
	if a == parent[a]:
		return a
	return find(parent[a])

def union(a, b):
	a = find(a)
	b = find(b)
	if a > b:
		parent[b] = a
		count[a] += count[b]
		print(count[a])
	elif a < b:
		parent[a] = b
		count[b] +=count[a]
		print(count[b])
	else:
		print(count[a])

t = int(input())
for _ in range(t):
	f = int(input())
	parent = {}
	count = {}
	for _ in range(f):
		front, back = input().split()
		if front not in parent:
			parent[front] = front
			count[front] = 1
		if back not in parent:
			parent[back] = back
			count[back] = 1
		union(front, back)