def expect(cnd, err_msg):
	if not cnd:
		print(err_msg)


def nbr_of_laps(x, y):
	max_lapses = x * y
	x2 = x
	while x2 <= max_lapses:
		if x2 % y == 0:
			return [x2 / x, x2 / y]
		x2 += x
	return [0, 0]


def main():
	expect(nbr_of_laps(5, 3)[0] == 3, 'x = 5, y = 3 The number of laps for Bob is wrong. Expected 3, got {}'.format(nbr_of_laps(5, 3)[0]))
	expect(nbr_of_laps(5, 3)[1] == 5, 'x = 5, y = 3 The number of laps for Charles is wrong. Expected 5, got {}'.format(nbr_of_laps(5, 3)[1]))
	expect(nbr_of_laps(4, 6)[0] == 3, 'x = 4, y = 6 The number of laps for Charles is wrong. Expected 3, got {}'.format(nbr_of_laps(4, 6)[0]))
	expect(nbr_of_laps(4, 6)[1] == 2, 'x = 4, y = 6 The number of laps for Charles is wrong. Expected 2, got {}'.format(nbr_of_laps(4, 6)[1]))
	expect(nbr_of_laps(5, 5)[0] == 1, 'x = 5, y = 5 The number of laps for Bob is wrong. Expected 1, got {}'.format(nbr_of_laps(5, 5)[0]))
	expect(nbr_of_laps(5, 5)[1] == 1, 'x = 5, y = 5 The number of laps for Charles is wrong. Expected 1, got {}'.format(nbr_of_laps(5, 5)[1]))

main()
