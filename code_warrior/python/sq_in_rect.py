def sqInRect(lng, wdth):
	if lng == wdth:
		return None
	result = []
	while True:
		if lng == wdth:
			result.append(lng)
			break
		if lng < wdth:
			result.append(lng)
			wdth -= lng
		if wdth < lng:
			result.append(wdth)
			lng -= wdth
		if wdth == 1:
			for i in range(lng):
				result.append(1)
			break
		if lng == 1:
			for i in range(wdth):
				result.append(1)
			break
	return result


import codewars_test as test

test.assert_equals(sqInRect(5, 5), None)
test.assert_equals(sqInRect(5, 3), [3, 2, 1, 1])
test.assert_equals(sqInRect(20, 14), [14, 6, 6, 2, 2, 2])
test.assert_equals(sqInRect(37, 14), [14, 14, 9, 5, 4, 1, 1, 1, 1])
