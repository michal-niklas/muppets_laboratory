import Test as test


def isSolved(board):
	# -1 if the board is not solved yet, 1 if X won, 2 if O won, or 0 if it's a cat's game (i.e. a draw).
	result = 0
	for y in range(3):
		if board[0][y] == board[1][y] == board[2][y] and board[0][y] > 0:
			return board[0][y]
	for x in range(3):
		if board[x][0] == board[x][1] == board[x][2] and board[x][0] > 0:
			return board[x][0]
	if board[0][0] == board[1][1] == board[2][2] and board[1][1] > 0:
		return board[1][1]
	if board[2][0] == board[1][1] == board[0][2] and board[1][1] > 0:
		return board[1][1]
	for y in range(3):
		for x in range(3):
			if board[x][y] == 0:
				result = -1
	return result


# You can use test.expect(boolean, [optional] string) to test your code
test.assert_equals(isSolved([[0,0,1],
                             [0,1,2],
                             [2,1,0]]), -1)

test.assert_equals(isSolved([[1,1,1],
                             [0,1,2],
                             [2,1,0]]), 1)

test.assert_equals(isSolved([[0,0,2],
                             [0,2,2],
                             [2,1,0]]), 2)


test.assert_equals(isSolved([[2,2,1],
                             [1,1,2],
                             [2,1,1]]), 0)


test.assert_equals(isSolved([[1,2,0],
                             [0,1,2],
                             [0,0,1]]), 1)


