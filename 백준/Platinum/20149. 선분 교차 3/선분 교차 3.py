x1, y1, x2, y2 = map(int, input().split())
x3, y3, x4, y4 = map(int, input().split())	

d = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)

if d == 0:
	if (x2 - x1) * (y3 - y1) != (y2 - y1) * (x3 - x1):
		print(0)
	else:
		a = sorted([(x1, y1), (x2, y2)])
		b = sorted([(x3, y3), (x4, y4)])
		lo = max(a[0], b[0])
		hi = min(a[1], b[1])
		if lo > hi:
			print(0)
		elif lo == hi:
			print(1)
			print(lo[0], lo[1])
		else:
			print(1)
else:
	tn = (x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)
	un = -((x1 - x2) * (y1 - y3) - (y1 - y2) * (x1 - x3))
	dd = d
	if dd < 0:
		tn, un, dd = -tn, -un, -dd

	if 0 <= tn <= dd and 0 <= un <= dd:
		px = x1 + (x2 - x1) * tn / dd
		py = y1 + (y2 - y1) * tn / dd
		print(1)
		print(px, py)
	else:
		print(0)