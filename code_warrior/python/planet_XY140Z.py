def formula(n):
	return 3 * n * (n + 1) / 2

FINANCE_CACHE = {0: 0, 1: 3}

def finance2(n):
	try:
		return FINANCE_CACHE[n]
	except KeyError:
		if n < 1:
			return 0
		if n == 1:
			return 3
		r = finance(n - 1) + formula(n)
		FINANCE_CACHE[n] = r
		return r


def finance(n):
	return n*(n+1)*(n+2)/2

for i in range(10):
	print("%d = %d" % (i, finance(i)))

import codewars_test as test

test.assert_equals(finance(5), 105)
test.assert_equals(finance(6), 168)
test.assert_equals(finance(8), 360)
test.assert_equals(finance(15), 2040)
