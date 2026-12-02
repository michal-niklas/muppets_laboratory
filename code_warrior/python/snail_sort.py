"""
1 - 1
2 - 3
3 - 5
4 - 7
5 - 9


12345
67890
12345
67890
12345


"""


def snail(snail_map):
	n = len(snail_map)
	if n < 1:
		return snail_map
	if n == 1:
		return snail_map[0]

	result = []
	dir_changes = [[0, 1], [1, 0], [0, -1], [-1, 0]]
	x = 0
	y = -1
	x_dir = 0
	y_dir = 0
	dir_change = 0
	max_dir_changes = n * 2 - 1
	while dir_change < max_dir_changes:
		(x_dir, y_dir) = dir_changes[dir_change % 4]
		for _ in range(n):
			x += x_dir
			y += y_dir
			result.append(snail_map[x][y])
		dir_change += 1

		n -= 1
		x_dir, y_dir = dir_changes[dir_change % 4]
		for _ in range(n):
			x += x_dir
			y += y_dir
			result.append(snail_map[x][y])
		dir_change += 1
	return result


import codewars_test as test

array = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
expected = [1, 2, 3, 6, 9, 8, 7, 4, 5]
test.assert_equals(snail(array), expected)


array = [[1, 2, 3], [8, 9, 4], [7, 6, 5]]
expected = [1, 2, 3, 4, 5, 6, 7, 8, 9]
test.assert_equals(snail(array), expected)

array = [[1, 2, 3], [8, 9, 4], [7, 6, 5]]
expected = [1, 2, 3, 4, 5, 6, 7, 8, 9]
test.assert_equals(snail(array), expected)
