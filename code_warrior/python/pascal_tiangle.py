import Test as test


def next_row(row):
	result = [row[0]]
	for i in range(len(row) - 1):
		result.append(row[i] + row[i + 1])
	result.append(row[-1])
	return result


def pascal(p):
	if p < 1:
		return []
	if p == 1:
		return [[1]]
	if p == 2:
		return [[1], [1, 1]]
	result = pascal(p - 1)
	result.append(next_row(result[-1]))
	return result


test.assert_equals(pascal(1), [[1]])
test.assert_equals(pascal(5), [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]])
