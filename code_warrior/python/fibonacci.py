import Test as test


def fibonacci(n):
	fib_results = {}

	def fibonacci_helper(n):
		if n in [0, 1]:
			return n
		try:
			result = fib_results[n]
		except KeyError:
			result = fibonacci_helper(n - 1) + fibonacci_helper(n - 2)
			fib_results[n] = result
		return result
	return fibonacci_helper(n)


test.describe('Kata Test Suite')
test.it('should calculate large Fibonacci numbers')
test.assert_equals(fibonacci(70), 190392490709135)
test.assert_equals(fibonacci(60), 1548008755920)
test.assert_equals(fibonacci(50), 12586269025)
