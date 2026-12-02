def compute_lcm(x, y):
	if x > y:
		greater = x
	else:
		greater = y

	while True:
		if greater % x == 0 and greater % y == 0:
			lcm = greater
			break
		greater += 1
	return lcm


def compute_gcd(x, y):
	while y:
		x, y = y, x % y
	return x


def subtract_fractions(a, b, x, y):
	# a/b - x/y
	lcm = compute_lcm(b, y)
	a1, _ = divmod(lcm, b)
	x1, _ = divmod(lcm, y)
	diff = a*a1 - x*x1
	gcd = compute_gcd(diff, lcm)
	r1, _ = divmod(diff, gcd)
	r2, _ = divmod(lcm, gcd)
	return r1, r2


def decompose_num(n, m, start, r):
	print('decompose_num(%d, %d, %d, %s)' % (n, m, start, r))
	x, y = divmod(n, m)
	if y == 0:
		r.append(str(x))
		return
	d1 = float(n) / float(m)
	print('d1(%.8f)' % (d1))
	z1, z2 = divmod(n, m)
	print('reszty (%.d, %d)' % (z1, z2))
	i = start
	cnt = 0
	while i < m:
		cnt += 1
		d2 = 1.0 / float(i)
		if d2 < d1:
			print('i = %d' % (i))
			print('ds(%.8f)' % (1.0 / start))
			print('d2(%.8f), cnt=%d' % (d2, cnt))
			r.append("1/%d" % (i))
			# zmniejszamy n, m
			n2, m2 = subtract_fractions(n, m, 1, i)
			decompose_num(n2, m2, i + 1, r)
			return
		i += 1
	r.append("%d/%d" % (n, m))


def decompose(n):
	r = []
	if not n:
		return r
	if n == '0':
		return r
	if '.' in n:
		x, y = n.split('.')
		x = y
		y = 100
	else:
		x, y = n.split('/')
	decompose_num(int(x), int(y), 2, r)
	return r


def test_unit():
	import codewars_test as test
	#test.assert_equals(decompose('0'), [])
	#test.assert_equals(decompose('3/4'), ["1/2", "1/4"])
	#test.assert_equals(decompose('4/5'), ["1/2", "1/4", "1/20"])
	test.assert_equals(decompose('0.66'), ["1/2", "1/7", "1/59", "1/5163", "1/53307975"])
	#test.assert_equals(decompose('75/3'), ["25"])


def test_subtract(n1, m1, n2, m2):
	x, y = subtract_fractions(n1, m1, n2, m2)
	print("z %d/%d po odjeciu %d/%d zostalo %d/%d" % (n1, m1, n2, m2, x, y))


def test1():
	test_subtract(1, 2, 1, 3)


test_unit()
