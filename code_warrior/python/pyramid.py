import Test as test

def create_table(n):
	result = [1, ]
	for i in range(n):
		result.append(1)
	return result

def pyramid(n):
	result = []
	for i in range(n):
		result.append(create_table(i))
	return result

test.assert_equals(pyramid(0), [])
test.assert_equals(pyramid(1), [[1]])
test.assert_equals(pyramid(2), [[1], [1, 1]])
test.assert_equals(pyramid(3), [[1], [1, 1], [1, 1, 1]])
