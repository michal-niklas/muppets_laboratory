import Test as test

VALID_DIGITS = [1, 2, 3, 4, 5, 6, 7, 8, 9]


def make_small_group(board, starty, startx):
	group = []
	for y in range(starty, starty + 3):
		for x in range(startx, startx + 3):
			group.append(board[y][x])
	return group


def check_group(group):
	return sorted(group) == VALID_DIGITS


def validSolution(board):
	# check zero
	try:
		for i in range(9):
			for j in range(9):
				if board[j][i] not in VALID_DIGITS:
					print('zero problem!')
					return False
	except:
		print('size problem!')
		return False
	for i in range(9):
		group = board[i]
		if not check_group(group):
			return False
	for i in range(9):
		group = []
		for j in range(9):
			group.append(board[j][i])
		if not check_group(group):
			return False
	for starty in range(0, 9, 3):
		for startx in range(0, 9, 3):
			if not check_group(make_small_group(board, starty, startx)):
				return False
	return True


test.assert_equals(validSolution([[5, 3, 4, 6, 7, 8, 9, 1, 2],
		[6, 7, 2, 1, 9, 5, 3, 4, 8],
		[1, 9, 8, 3, 4, 2, 5, 6, 7],
		[8, 5, 9, 7, 6, 1, 4, 2, 3],
		[4, 2, 6, 8, 5, 3, 7, 9, 1],
		[7, 1, 3, 9, 2, 4, 8, 5, 6],
		[9, 6, 1, 5, 3, 7, 2, 8, 4],
		[2, 8, 7, 4, 1, 9, 6, 3, 5],
		[3, 4, 5, 2, 8, 6, 1, 7, 9]]), True)


test.assert_equals(validSolution([[5, 3, 4, 6, 7, 8, 9, 1, 2],
		[6, 7, 2, 1, 9, 0, 3, 4, 9],
		[1, 0, 0, 3, 4, 2, 5, 6, 0],
		[8, 5, 9, 7, 6, 1, 0, 2, 0],
		[4, 2, 6, 8, 5, 3, 7, 9, 1],
		[7, 1, 3, 9, 2, 4, 8, 5, 6],
		[9, 0, 1, 5, 3, 7, 2, 1, 4],
		[2, 8, 7, 4, 1, 9, 6, 3, 5],
		[3, 0, 0, 4, 8, 1, 1, 7, 9]]), False)
