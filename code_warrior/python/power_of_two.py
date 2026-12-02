import Test as test

import math

def power_of_two(x):
	i = 0
	while True:
		p = math.pow(2, i)
		if x < p:
			return False
		if x == p:
			return True
		i += 1


test.assert_equals(power_of_two(0), False)
test.assert_equals(power_of_two(1), True)
test.assert_equals(power_of_two(2), True)
test.assert_equals(power_of_two(8), True)
test.assert_equals(power_of_two(16), True)
test.assert_equals(power_of_two(32), True)
test.assert_equals(power_of_two(4096), True)
test.assert_equals(power_of_two(5), False)
