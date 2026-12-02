import Test as test

def ones_counter(inp):
	result = []
	one_cnt = 0
	for x in inp:
		if x == 1:
			one_cnt += 1
		else:
			if one_cnt > 0:
				result.append(one_cnt)
				one_cnt = 0
	if one_cnt > 0:
		result.append(one_cnt)
		one_cnt = 0
	return result

test.assert_equals(ones_counter([0]), [])
test.assert_equals(ones_counter([1, 0, 1, 1]), [1, 2])
test.assert_equals(ones_counter([0, 0, 0, 0, 0, 0, 0, 0]), [])
test.assert_equals(ones_counter([1,1,1,1,1]), [5])
test.assert_equals(ones_counter([1, 1, 1, 0, 0, 1, 0, 1, 1, 0]), [3, 1, 2])
test.assert_equals(ones_counter([0, 0, 0, 1, 0, 0, 1, 1]), [1, 2])
test.assert_equals(ones_counter([1, 0, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0, 1]), [1, 2, 4, 1])
