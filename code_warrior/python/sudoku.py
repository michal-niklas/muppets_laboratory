import Test

def check_solved(table):
	"""check if sudoku table is solved"""
	for row in table:
		if '.' in row:
			return 0
	return 1


DIGITS = '123456789'


def solve_sudoku(table):
	"""solves sudoku table"""
	step = 0
	available = {}
	while 1:
		solved = check_solved(table)
		if solved:
			return table
		step += 1

		# wstepne wypelnione
		for i in range(9):
			for j in range(9):
				key = '%d%d' % (i, j)
				if not table[i][j] in DIGITS:
					available[key] = DIGITS
				else:
					available[key] = ''

		# sprawdzanie w poziomie
		for i in range(9):
			row = table[i]
			for c in row:
				if c in DIGITS:
					for j in range(9):
						key = '%d%d' % (i, j)
						available[key] = available[key].replace(c, '')

		# sprawdzanie w pionie
		for j in range(9):
			for i in range(9):
				c = table[i][j]
				if c in DIGITS:
					for k in range(9):
						key = '%d%d' % (k, j)
						available[key] = available[key].replace(c, '')

		# sprawdzanie w grupie
		for grp_x in range(3):
			for grp_y in range(3):
				chars_in_grp = []
				for i in range(3):
					for j in range(3):
						x = grp_x * 3 + i
						y = grp_y * 3 + j
						if table[x][y] in DIGITS:
							chars_in_grp .append(table[x][y])
				for c in chars_in_grp:
					for i in range(3):
						for j in range(3):
							x = grp_x * 3 + i
							y = grp_y * 3 + j
							key = '%d%d' % (x, y)
							available[key] = available[key].replace(c, '')

		# wypelnianie tych, ktore maja tylko jedna cyfre
		changed = 0
		for j in range(9):
			for i in range(9):
				key = '%d%d' % (i, j)
				if len(available[key]) == 1:
					changed += 1
					x = int(key[0])
					y = int(key[1])
					table[x][y] = available[key]
		if not changed:
			print('don''t know what to do next :( !!!')
			return None


def puzzle2strtable(puzzle):
	strtable = []
	for row in puzzle:
		strrow = [str(i) for i in row]
		strrow = ''.join(strrow)
		strrow = strrow.replace('0', '.')
		strtable.append(list(strrow))
	print(strtable)
	return strtable


def strtable2arr(result_str_arr):
	result = []
	for row in result_str_arr:
		result.append([int(i) for i in row])
	return result


def sudoku(puzzle):
	"""return the solved puzzle as a 2d array of 9 x 9"""
	result_str_arr = solve_sudoku(puzzle2strtable(puzzle))
	return strtable2arr(result_str_arr)



Test.describe('Sudoku')

puzzle = [[5,3,0,0,7,0,0,0,0],
	[6,0,0,1,9,5,0,0,0],
	[0,9,8,0,0,0,0,6,0],
	[8,0,0,0,6,0,0,0,3],
	[4,0,0,8,0,3,0,0,1],
	[7,0,0,0,2,0,0,0,6],
	[0,6,0,0,0,0,2,8,0],
	[0,0,0,4,1,9,0,0,5],
	[0,0,0,0,8,0,0,7,9]]

solution = [[5,3,4,6,7,8,9,1,2],
	[6,7,2,1,9,5,3,4,8],
	[1,9,8,3,4,2,5,6,7],
	[8,5,9,7,6,1,4,2,3],
	[4,2,6,8,5,3,7,9,1],
	[7,1,3,9,2,4,8,5,6],
	[9,6,1,5,3,7,2,8,4],
	[2,8,7,4,1,9,6,3,5],
	[3,4,5,2,8,6,1,7,9]]


Test.it('Puzzle 1')
Test.assert_equals(sudoku(puzzle), solution, "Incorrect solution for the following puzzle: " + str(puzzle))
