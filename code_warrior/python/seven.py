# https://www.codewars.com/kata/55e6f5e58f7817808e00002e/train/python


def seven(m):
	# 371 -> 37 − (2×1) -> 37 − 2 = 35
	n = m
	divisible_num = None
	steps = 0
	while n >= 100:
		steps += 1
		n, r = divmod(n, 10)
		n -= 2 * r
	divisible_num = n
	return divisible_num, steps


import codewars_test as test

@test.describe("Divisibility by 7")
def tests():
	@test.it("basic tests")
	def basics():
		test.assert_equals(seven(1603), (7, 2))
		test.assert_equals(seven(371), (35, 1))
		test.assert_equals(seven(483), (42, 1))
		test.assert_equals(seven(483595), (28, 4))

