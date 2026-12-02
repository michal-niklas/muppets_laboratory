#!/usr/bin/env python2

import Test as test

MEMOIZED_SUMS = {}

def f(n, m):
	"""for i from 1 to n, do i % m and return the sum"""
	def sum_first_integers(l):
		try:
			return MEMOIZED_SUMS[l]
		except KeyError:
			r, _ = divmod(l * (l + 1), 2)
			MEMOIZED_SUMS[l] = r
			return r
	#print('n=%s    m=%s' % (n, m))
	part = sum_first_integers(m - 1)
	rest = sum_first_integers(n % m)
	return part * (n / m) + rest

test.describe('')
test.it('f(10, 5)')
test.assert_equals(f(10, 5), 20)

test.it('f(20, 20)')
test.assert_equals(f(20, 20), 190)

test.it('f(15, 10)')
test.assert_equals(f(15, 10), 60)
