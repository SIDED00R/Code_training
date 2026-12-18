from collections import deque
k, n = map(int, input().split())
answer = set()
answer_num = set()
q = deque([[0, 1, k]])
visited = set()
while len(answer) != n:
	a, b, c = q.popleft()
	if a > 0 and b > 0 and c > 0 and a != b != c and a not in answer_num and b not in answer_num and c not in answer_num:
		answer_num.add(a)
		answer_num.add(b)
		answer_num.add(c)
		answer.add((a, b, c))
		if len(answer) == n:
			break
	fa, fb, fc = k * (b + c) - a, b, c
	sa, sb, sc = a, k * (a + c) - b, c
	ta, tb, tc = a, b, k * (a + b) - c
	if (fa, fb, fc) not in visited:
		visited.add((fa, fb, fc))
		q.append([fa, fb, fc])
	if (sa, sb, sc) not in visited:
		visited.add((sa, sb, sc))
		q.append([sa, sb, sc])
	if (ta, tb, tc) not in visited:
		visited.add((ta, tb, tc))
		q.append([ta, tb, tc])
for now in answer:
	a, b, c = now
	print(a, b, c)