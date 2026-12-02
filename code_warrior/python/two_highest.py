import Test as test

def two_highest(arr):
	result = []
	if arr:
		highest = arr[0]
		for x in arr[1:]:
			if x > highest:
				highest = x
		result.append(highest)
		highest2 = None
		for x in arr:
			if x < highest:
				if highest2 is None or x > highest2:
					highest2 = x
		if highest2 is not None:
			result.append(highest2)
	return result

test.assert_equals(two_highest([15, 20, 20, 17]), [20, 17])
test.assert_equals(two_highest([4, 10, 10, 9]), [10, 9])
test.assert_equals(two_highest([1, 1, 1]), [1,])
test.assert_equals(two_highest([]), [])
