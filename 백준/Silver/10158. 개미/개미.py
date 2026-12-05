def find(length, start, time):
	straight = length - start
	time %= length * 2
	if time > straight:
		time -= straight
	else:
		return start + time
	if time > length:
		return time - length
	else:
		return length - time

w, h = map(int, input().split())
p, q = map(int, input().split())
t = int(input())

print(find(w, p, t), find(h, q, t))
