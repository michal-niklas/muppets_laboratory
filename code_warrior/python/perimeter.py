FIBONACCI_ARR = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233]

def fill_fibonacci(n):
	while n > len(FIBONACCI_ARR):
		prev2 = FIBONACCI_ARR[-2]
		prev1 = FIBONACCI_ARR[-1]
		FIBONACCI_ARR.append(prev2 + prev1)


def perimeter(n):
	r = 0
	fill_fibonacci(n + 2)
	for i in range(n + 2):
		r += FIBONACCI_ARR[i]
	r *= 4
	return r


import codewars_test as test


@test.describe('Testing...')
def _():
	@test.it('Fixed tests')
	def _():
		test.assert_equals(perimeter(5), 80)
		test.assert_equals(perimeter(7), 216)
		test.assert_equals(perimeter(20), 114624)
		test.assert_equals(perimeter(30), 14098308)
		test.assert_equals(perimeter(100), 6002082144827584333104)
		test.assert_equals(perimeter(500), 2362425027542282167538999091770205712168371625660854753765546783141099308400948230006358531927265833165504)
