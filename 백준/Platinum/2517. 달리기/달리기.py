import sys
def main():
	data = sys.stdin.buffer.read().split()
	n = int(data[0])
	line = list(map(int, data[1:1+n]))

	sort_line = sorted([(line[i] << 19) | i for i in range(n)])
	rank = [0] * n
	mask = (1 << 19) - 1
	for r in range(n):
		rank[sort_line[r] & mask] = n - r
	tree = [0] * (n + 1)
	answer = [0] * n
	for now_idx in range(n):
		idx = rank[now_idx]

		better_before = 0
		pos = idx - 1
		while pos:
			better_before += tree[pos]
			pos &= pos - 1

		answer[now_idx] = better_before + 1

		pos = idx
		while pos <= n:
			tree[pos] += 1
			pos += pos & -pos

	sys.stdout.write('\n'.join(map(str, answer)) + '\n')
main()