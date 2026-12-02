import Test as test


def countBits(n):
	b = bin(n)
	return b.count('1')


test.assert_equals(countBits(0), 0)
test.assert_equals(countBits(4), 1)
test.assert_equals(countBits(7), 3)
test.assert_equals(countBits(9), 2)
test.assert_equals(countBits(10), 2)
