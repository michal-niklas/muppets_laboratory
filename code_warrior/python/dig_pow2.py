def dig_pow(n, p):
	sn = str(n)
	n2 = 0
	for pp in range(len(sn)):
		n2 += int(sn[pp]) ** (pp + p)
	if n2 > 0:
		x, y = divmod(n2, n)
		if y == 0:
			return x
	return -1

import codewars_test as test

@test.describe("Fixed tests")
def fixed_test():
	@test.it("Samples")
	def sample_tests():
		test.assert_equals(dig_pow(89, 1), 1)
		test.assert_equals(dig_pow(92, 1), -1)
		test.assert_equals(dig_pow(46288, 3), 51)
		test.assert_equals(dig_pow(41, 5), 25)
		test.assert_equals(dig_pow(114, 3), 9)
		test.assert_equals(dig_pow(8, 3), 64)
