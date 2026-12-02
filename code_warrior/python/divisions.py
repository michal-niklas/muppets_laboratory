import Test as test

def divisions(n, divisor):
	result = 0
	while n >= divisor:
		result += 1
		n, r = divmod(n, divisor)
	return result

test.assert_equals(divisions(6, 2), 2)
test.assert_equals(divisions(100, 2), 6)
test.assert_equals(divisions(2450, 5), 4)
test.assert_equals(divisions(9999, 3), 8)
test.assert_equals(divisions(2, 3), 0)
test.assert_equals(divisions(5, 5), 1)
