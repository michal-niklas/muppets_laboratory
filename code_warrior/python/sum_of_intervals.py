def sum_of_intervals(intervals):
	result = 0
	while 1:
		is_overlapped = 0
		for i in range(len(intervals) - 1):
			for j in range(i + 1, len(intervals), 1):
				a1, a2 = intervals[i]
				if a1 == 0 and a2 == 0:
					continue
				b1, b2 = intervals[j]
				if b1 == 0 and b2 == 0:
					continue
				if a1 <= b1 <= a2 or a1 <= b2 <= a2 or b1 <= a1 <= b2 or b1 <= a2 <= b2:
					is_overlapped = 1
					intervals[i] = (min(a1, b1), max(a2, b2))
					intervals[j] = (0, 0)
		if is_overlapped == 0:
			break

	for x, y in intervals:
		result += y - x
	return result


import codewars_test as test

@test.describe("Fixed tests")
def fixed_tests():
	@test.it("Tests")
	def it_1():
		test.assert_equals(sum_of_intervals([(1, 5)]), 4)
		test.assert_equals(sum_of_intervals([(1, 5), (6, 10)]), 8)
		test.assert_equals(sum_of_intervals([(1, 5), (1, 5)]), 4)
		test.assert_equals(sum_of_intervals([(1, 4), (7, 10), (3, 5)]), 7)

	@test.it("Large numbers")
	def it_2():
		test.assert_equals(sum_of_intervals([(-1_000_000_000, 1_000_000_000)]), 2_000_000_000)
		test.assert_equals(sum_of_intervals([(0, 20), (-100_000_000, 10), (30, 40)]), 100_000_030)
