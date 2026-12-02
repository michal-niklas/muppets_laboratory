import Test as test

import math

def newton(n, k):
	return math.factorial(n) / (math.factorial(k) * math.factorial(n - k))

def projectPartners(n):
	return newton(n, 2)


test.assert_equals(projectPartners(2), 1)
test.assert_equals(projectPartners(3), 3)
test.assert_equals(projectPartners(4), 6)
test.assert_equals(projectPartners(5), 10)
