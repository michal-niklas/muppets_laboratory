# https://www.codewars.com/kata/52503c77e5b972f21600000e/train/python

def largest_difference(data):
	r = 0
	for i in range(len(data)):
		for j in range(i + 1, len(data)):
			if data[i] <= data[j]:
				idx_diff = j - i
				if idx_diff > r:
					r = idx_diff
	return r


import codewars_test as test


@test.describe("Tests")
def test_group():
	@test.it("Sample tests")
	def test_case():
		test.assert_equals(largest_difference([9, 4, 1, 10, 3, 4, 0, -1, -2]), 4)
		test.assert_equals(largest_difference([3, 2, 1]), 0)
		test.assert_equals(largest_difference([1, 2, 3]), 2)
		test.assert_equals(largest_difference([9, 4, 1, 2, 3, 0, -1, -2]), 2)
		test.assert_equals(largest_difference([9, 4, 1, 2, 3, 4, 0, -1, -2]), 4)
		test.assert_equals(largest_difference([78, 88, 64, 94, 17, 91, 57, 69, 38, 62, 13, 17, 35, 15, 20]), 10)
		test.assert_equals(largest_difference([4, 3, 3, 1, 5, 2]), 4)
