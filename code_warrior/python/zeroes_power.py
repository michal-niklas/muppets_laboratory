import Test as test

# '15511210040000002694053888


def zeros1(n):
	x = n / 10
	return x + 1


def power_n(n):
	r = 1
	for i in range(2, n + 1):
		r *= i
	return r

def zeros(n):
	r = 0
	if n >= 5:
		i = 0
		while 1:
			i += 1
			if 5 ** i > n:
				break
			r += n / (5 ** i)
	return r


if 1:
	test.assert_equals(zeros(4), 0)
	test.assert_equals(zeros(5), 1)
	test.assert_equals(zeros(6), 1)
	test.assert_equals(zeros(9), 1)
	test.assert_equals(zeros(10), 2)
	test.assert_equals(zeros(12), 2)
	test.assert_equals(zeros(14), 2)
	test.assert_equals(zeros(15), 3)
	test.assert_equals(zeros(19), 3)
	test.assert_equals(zeros(20), 4)
test.assert_equals(zeros(26), 6)
test.assert_equals(zeros(30), 7)
