"""
Given u0 = 1, u1 = 2 and the relation 6 un un+1 - 5 un un+2 + un+1 un+2 = 0 calculate un for any integer n >= 0.
Examples:

Call fcn the function such as fcn(n) = un.

fcn(17) -> 131072; fcn(21) -> 2097152


"""


CACHE = {0: 1, 1: 2, 2: 4}


def fcn(n):
	return 2**n


def fcn1(n):
	try:
		return CACHE[n]
	except KeyError:
		fill_cache(n)
	return CACHE[n]


def fill_cache(m):
	for n in range(3, m):
		try:
			x = CACHE[n]
		except KeyError:
			a = CACHE[n - 2]
			b = CACHE[n - 1]
			CACHE[n] = 6 * a * b / (5 * a - b)


fill_cache(43)

for i in range(20):
	print('%s->%d' % (i, fcn(i)))


"""


6ab - 5ac + bc = 0
6ab = 5ac -bc
6ab = c(5a-b)
6ab/(5a-b) = c

12 / (5-2)

"""

import codewars_test as test


def tests():
	@test.it("basic tests")
	def basics():
		test.assert_equals(fcn(17), 131072)
		test.assert_equals(fcn(21), 2097152)
		test.assert_equals(fcn(43), 8796093022208)
		test.assert_equals(fcn(19), 524288)
