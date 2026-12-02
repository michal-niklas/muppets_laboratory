import codewars_test as test

def count_bits(n):
	result = 0
	while n > 0:
		n, r = divmod(n, 2)
		if r != 0:
			result += 1
	return result


@test.describe("Fixed Tests")
def fixed_tests():
	@test.it("Basic Tests")
	def basic_tests():
		test.assert_equals(count_bits(0), 0)
		test.assert_equals(count_bits(4), 1)
		test.assert_equals(count_bits(7), 3)
		test.assert_equals(count_bits(9), 2)
		test.assert_equals(count_bits(10), 2)