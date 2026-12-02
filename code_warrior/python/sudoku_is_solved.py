import Test as test
import traceback
import sys


def check_numbers(nrs, info):
	r = ''.join(str(c) for c in sorted(nrs))
	if r != '123456789':
		raise ValueError("%s\n%s (%s)" % (info, nrs, r))


def check_row(board, row):
	nrs = []
	for i in range(9):
		nrs.append(board[row][i])
	check_numbers(nrs, "wrong value in row %d" % (row + 1))


def check_column(board, column):
	nrs = []
	for i in range(9):
		nrs.append(board[i][column])
	check_numbers(nrs, "wrong value in column %d" % (column + 1))


def check_group(board, ii, jj):
	nrs = []
	for i in range(3):
		for j in range(3):
			nrs.append(board[ii * 3 + i][jj * 3 + j])
	check_numbers(nrs, "wrong value in group %d:%d" % (ii, jj))


def done_or_not(board):
	"""board[i][j]"""
	try:
		for i in range(3):
			for j in range(3):
				check_group(board, i, j)
		for i in range(9):
			check_row(board, i)
		for i in range(9):
			check_column(board, i)
		for i in range(3):
			for j in range(3):
				check_group(board, i, j)
	except:
		return 'Try again!'
	return 'Finished!'


test.assert_equals(done_or_not([[1, 3, 2, 1, 1, 1, 4, 6, 8],
	[4, 9, 8, 2, 6, 1, 3, 7, 5],
	[7, 5, 6, 3, 8, 4, 2, 1, 9],
	[6, 4, 3, 1, 5, 8, 7, 9, 2],
	[5, 2, 1, 7, 9, 3, 8, 4, 6],
	[9, 8, 7, 4, 2, 6, 5, 3, 1],
	[2, 1, 4, 9, 3, 5, 6, 8, 7],
	[3, 6, 5, 8, 1, 7, 9, 2, 4],
	[8, 7, 9, 6, 4, 2, 1, 5, 3]]), 'Try again!')


test.assert_equals(done_or_not([[1, 3, 2, 5, 7, 9, 4, 6, 8],
	[4, 9, 8, 2, 6, 1, 3, 7, 5],
	[7, 5, 6, 3, 8, 4, 2, 1, 9],
	[6, 4, 3, 1, 5, 8, 7, 9, 2],
	[5, 2, 1, 7, 9, 3, 8, 4, 6],
	[9, 8, 7, 4, 2, 6, 5, 3, 1],
	[2, 1, 4, 9, 3, 5, 6, 8, 7],
	[3, 6, 5, 8, 1, 7, 9, 2, 4],
	[8, 7, 9, 6, 4, 2, 1, 5, 3]]), 'Finished!')


test.assert_equals(done_or_not([[1, 3, 2, 5, 7, 9, 4, 6, 8],
	[4, 9, 8, 2, 6, 1, 3, 7, 5],
	[7, 5, 6, 3, 8, 4, 2, 1, 9],
	[6, 4, 3, 1, 5, 8, 7, 9, 2],
	[5, 2, 1, 7, 9, 3, 8, 4, 6],
	[9, 8, 7, 4, 2, 6, 5, 3, 1],
	[2, 1, 4, 9, 3, 5, 6, 8, 7],
	[3, 6, 5, 8, 1, 7, 9, 2, 4],
	[8, 7, 9, 6, 4, 2, 1, 3, 5]]), 'Try again!')
