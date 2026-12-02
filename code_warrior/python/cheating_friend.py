import Test as test

def get_b(a, n, curr_b, sumn):
	if a > curr_b > n:
		return None
	x = a * curr_b
	y = sumn - a - curr_b
	if x == y:
		return curr_b
	if x > y:
#		curr_b = curr_b int((a + n) / 2)
		if curr_b >= n:
			return None
		return get_b(a, n, curr_b, sumn)
	if x < y:
		curr_b -= 1
		if curr_b <= a:
			return None
		return get_b(a, n, curr_b, sumn)


def remov_nb2(n):
	result = []
	sumn = (n + 1) * n / 2
	a = 1
	while a < n:
		curr_b = int((a + n) / 2)
		b = get_b(a, n, curr_b, sum_n)
		if b:
			result.append((a, b))
			result.append((b, a))
		a += 1
	return result



def remov_nb(n):
	result = []
	sumn = (n + 1) * n / 2
	for a in range(1, n):
		for b in range(a + 1, n):
			x = a * b
			y = sumn - a - b
			if x > y:
				break
			if x == y:
				print("a=%d b=%d" % (a, b))
				print("       ok: a*b=%d    sum-a-b=%d" % (x, y))
				print("poprzedni: a*b=%d    sum-a-b=%d" % (a * (b-1), y - 1))
				print("nastepny : a*b=%d    sum-a-b=%d" % (a * (b+1), y + 1))
				result.append((a, b))
				result.append((b, a))
				break
			b -= 1
		a += 1
	return result



test.assert_equals(remov_nb(21), [])
test.assert_equals(remov_nb(22), [])
test.assert_equals(remov_nb(23), [])
test.assert_equals(remov_nb(24), [])
test.assert_equals(remov_nb(25), [])
test.assert_equals(remov_nb(26), [(15, 21), (21, 15)])
test.assert_equals(remov_nb(100), [])
test.assert_equals(remov_nb(101), [(55, 91), (91, 55)])
#test.assert_equals(remov_nb(1000003), [])
