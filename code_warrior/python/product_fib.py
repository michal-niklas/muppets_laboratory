import Test as test


FIBONACCI_ARR = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233]


def productFib(prod):
	while FIBONACCI_ARR[-1] * FIBONACCI_ARR[-2] < prod:
		FIBONACCI_ARR.append(FIBONACCI_ARR[-1] + FIBONACCI_ARR[-2])
	for i in range(len(FIBONACCI_ARR) - 1):
		if FIBONACCI_ARR[i] * FIBONACCI_ARR[i + 1] == prod:
			return [FIBONACCI_ARR[i], FIBONACCI_ARR[i + 1], True]
		if FIBONACCI_ARR[i] * FIBONACCI_ARR[i + 1] > prod:
			return [FIBONACCI_ARR[i], FIBONACCI_ARR[i + 1], False]


test.assert_equals(productFib(4895), [55, 89, True])
test.assert_equals(productFib(5895), [89, 144, False])
