import Test


def get_live_neighbours_cnt(cells, x, y):
	result = 0
	for x1 in (x - 1, x, x + 1):
		for y1 in (y - 1, y, y + 1):
				if x1 >= 0 and x1 < len(cells[y]):
					if y1 >= 0 and y1 < len(cells):
						if cells[y1][x1] == 1:
							result += 1
	result -= cells[y][x]
	return result


def copy_cells(cells):
	return [row[:] for row in cells]


def next_gen(cells):
	result = copy_cells(cells)
	if cells:
		if cells[0]:
			for y in range(len(cells)):
				for x in range(len(cells[0])):
					live_neighbours_cnt = get_live_neighbours_cnt(cells, x, y)
					if cells[y][x] == 0:  # dead cell
						if live_neighbours_cnt == 3:
							result[y][x] = 1
					else:   # live cell
						if live_neighbours_cnt < 2 or live_neighbours_cnt > 3:
							result[y][x] = 0
	return result


def show_cells(cells0, title):
	cells = cells0[:]
	cells.reverse()
	print('-' * 20)
	print('%s' % (title))
	for row in cells:
		print(row)
	print('-' * 20)


def test_arr(cells, cells_excepted, txt=None):
	if not txt:
		txt = str(cells)
	#show_cells(cells, 'cells')
	cells_r = next_gen(cells)
	#show_cells(cells_excepted, 'excepted')
	#show_cells(cells_r, 'result')
	Test.assert_equals(cells_r, cells_excepted, txt)


Test.assert_equals(next_gen([[]]), [[]], "Should work with empty array")

Test.assert_equals(next_gen([[1]]), [[0]])
Test.assert_equals(next_gen([[0]]), [[0]])

Test.assert_equals(next_gen([[1, 1]]), [[0, 0]])
Test.assert_equals(next_gen([[0, 0]]), [[0, 0]])

Test.assert_equals(next_gen([[1, 1, 1]]), [[0, 1, 0]])
Test.assert_equals(next_gen([[0, 0, 0]]), [[0, 0, 0]])

test_arr([[1, 1, 1], [1, 1, 1]], [[1, 0, 1], [1, 0, 1]])
test_arr([[1, 1, 1], [1, 1, 1], [1, 1, 1]], [[1, 0, 1], [0, 0, 0], [1, 0, 1]])
#Test.assert_equals(next_gen([[0, 0, 0]]), [[0, 0, 0]])
