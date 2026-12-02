"""
4 --> 3 // we have 3 divisors - 1, 2 and 4
5 --> 2 // we have 2 divisors - 1 and 5
12 --> 6 // we have 6 divisors - 1, 2, 3, 4, 6 and 12
30 --> 8 // we have 8 divisors - 1, 2, 3, 5, 6, 10, 15 and 30
"""

def divisors(n):
	if n < 2:
		return 1
	result = 2
	i = 2

	max_n = n
	while i < max_n:
		q, r = divmod(n, i)
		if r == 0:
			if q == i:
				result += 1
			else:
				result += 2
			max_n = q
		#print('n=%d\ti=%d\tmax_n=%d' % (n, i, max_n))
		i += 1
	return result


import codewars_test as test


@test.describe("Fixed Tests")
def fixed_tests():
    @test.it('Basic Test Cases')
    def basic_test_cases():
        test.assert_equals(divisors(1), 1)
        test.assert_equals(divisors(4), 3)
        test.assert_equals(divisors(5), 2)
        test.assert_equals(divisors(12), 6)
        test.assert_equals(divisors(30), 8)
        test.assert_equals(divisors(4096), 13)
