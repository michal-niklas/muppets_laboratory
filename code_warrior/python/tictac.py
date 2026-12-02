import test

def is_solved(board):
	for i in range(3):
		if board[i][0] > 0 and board[i][0] == board[i][1] == board[i][2]:
			return board[i][0]
		if board[0][i] > 0 and board[0][i] == board[1][i] == board[2][i]:
			return board[0][1]
	if board[1][1] > 0:
		if board[0][0] == board[1][1] == board[2][2]:
			return board[1][1]
		if board[2][0] == board[1][1] == board[0][2]:
			return board[1][1]
	for i in range(3):
		for j in range(3):
			if board[i][j] == 0:
				return -1
	return 0

# not yet finished
board = [[0, 0, 1],
         [0, 1, 2],
         [2, 1, 0]]
test.assert_equals(is_solved(board), -1)

# winning row
board = [[1, 1, 1],
         [0, 2, 2],
         [0, 0, 0]]
test.assert_equals(is_solved(board), 1)

# winning column
board = [[2, 1, 2],
         [2, 1, 1],
         [1, 1, 2]]
test.assert_equals(is_solved(board), 1)

# draw
board = [[2, 1, 2],
         [2, 1, 1],
         [1, 2, 1]]
test.assert_equals(is_solved(board), 0)
