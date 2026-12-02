import math


def decompose_num(n, m):
	print('decompose_num(%d, %d)' % (n, m))
	r = []
	prefix = []
	if n % m == 0:
		return ["%d" % (n / m)]
	if n / m > 1:
		nn = int(n / m)
		prefix = [str(nn)]
		n -= m * nn
	while n != 0:
		x = math.ceil(float(m) / n)
		r.append(x)
		n = x * n - m
		m *= x
	return prefix + ['1/%d' % d for d in r]


def decompose(n):
	print('decompose(%s)' % (n))
	r = []
	if not n:
		return r
	if n == '0':
		return r
	if '.' in n:
		x, y = n.split('.')
		if int(x) > 0:
			r.append(x)
		x = y
		y = 10 ** len(y)
	else:
		x, y = n.split('/')
	r.extend(decompose_num(int(x), int(y)))
	#print('decompose(%s) = %s' % (n, r))
	return r


def test_unit():
	import codewars_test as test
	test.assert_equals(decompose('0'), [])
	test.assert_equals(decompose('3/4'), ["1/2", "1/4"])
	test.assert_equals(decompose('4/5'), ["1/2", "1/4", "1/20"])
	test.assert_equals(decompose('0.66'), ["1/2", "1/7", "1/59", "1/5163", "1/53307975"])
	test.assert_equals(decompose('75/3'), ["25"])
	test.assert_equals(decompose('75/2'), ["37", "1/2"])
	test.assert_equals(decompose('10/8'), ["1", "1/4"])
	test.assert_equals(decompose('1.25'), ["1", "1/4"])
	test.assert_equals(decompose('0.9'), ['1/2', '1/3', '1/15'])
	test.assert_equals(decompose('0.989'), ['1/2', '1/3', '1/7', '1/79', '1/6610', '1/99690819', '1/12146761380509000'])


test_unit()
