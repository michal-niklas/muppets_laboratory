import Test as test


def minimum_sum(values, n):
	'''sum the n smallest integers in the array values (not necessarily ordered)'''
	if not values:
		return 0
	if not n:
		return 0
	return sum(sorted(values)[:n])


def maximum_sum(values, n):
	'''sum the n largest integers in the array values (not necessarily ordered)'''
	if not values:
		return 0
	if not n:
		return 0
	return sum(sorted(values)[-n:])


values = [5, 4, 3, 2, 1]
test.assert_equals(minimum_sum(values, 2), 3)
test.assert_equals(maximum_sum(values, 3), 12)
