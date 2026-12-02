import Test as test

def nthterm(first, n, c):
	return n * c + first

test.assert_equals(nthterm(1, 2, 3), 7)
test.assert_equals(nthterm(2, 2, 2), 6)
test.assert_equals(nthterm(-50, 10, 20), 150)
