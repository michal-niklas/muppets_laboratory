import Test as test

import math

def is_prime(num):
	if num < 2:
		return False
	if num == 2:
		return True
	if num % 2 == 0:
		return False
	for i in range(3, int(math.sqrt(num)) + 1, 2):
		if num % i == 0:
			return False
	return True

  
  
test.assert_equals(is_prime(0), False, '0 is not prime')
test.assert_equals(is_prime(1), False, '1 is not prime')
test.assert_equals(is_prime(2), True, '2 is prime')
test.assert_equals(is_prime(3), True, '3 is prime')
test.assert_equals(is_prime(4), False, '4 is not prime')
test.assert_equals(is_prime(5), True, '5 is prime')
test.assert_equals(is_prime(13), True, '13 is prime')
test.assert_equals(is_prime(33), False, '33 is not prime')
test.assert_equals(is_prime(10000000001), False, '10000000001 is not prime')
test.assert_equals(is_prime(27961 * 101 * 3541), False, 'x10000000001 is not prime')
