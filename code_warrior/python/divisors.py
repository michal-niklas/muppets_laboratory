import Test


def divisors(n):
	result = []
	for i in range(2, int(n / 2) + 1):
		if n % i == 0:
			result.append(i)
	if result:
		return result
	return '%s is prime' % (n)


Test.assert_equals(divisors(15), [3, 5])
Test.assert_equals(divisors(12), [2, 3, 4, 6])
Test.assert_equals(divisors(13), "13 is prime")
