import Test as test


def breakChocolate(n, m):
	if n < 1 or m < 1:
		return 0
	return n * m - 1


test.assert_equals(breakChocolate(5, 2), 9)
test.assert_equals(breakChocolate(5, 1), 4)
test.assert_equals(breakChocolate(5, 5), 24)
test.assert_equals(breakChocolate(1, 1), 0)
