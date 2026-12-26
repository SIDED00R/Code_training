from collections import defaultdict

n = int(input())
weight = {}
weight_list = defaultdict(list)
tree = defaultdict(int)
rev_tree = defaultdict(list)
for i in range(n):
	line = list(map(int, input().split()))
	weight[i + 1] = line[0]
	for num in line[1:]:
		if num != -1:
			tree[i + 1] += 1
			rev_tree[num].append(i + 1)
			
stack = []
for i in range(1, n + 1):
	if i not in tree:
		stack.append(i)
		weight_list[i] = [0]

while stack:
	out = stack.pop()
	weight[out] += max(weight_list[out])
	for next_node in rev_tree[out]:
		if tree[next_node] <= 0:
			continue
		tree[next_node] -= 1
		weight_list[next_node].append(weight[out])
		if tree[next_node] == 0:
			stack.append(next_node)
			
for i in range(1, n + 1):
	print(weight[i])
			