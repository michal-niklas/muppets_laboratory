import Test as test

"""
count_change(10, [5,2,3]
2 2 2 2 2 2
2 2 3 3
2 3 5
5 5
"""


def count0(n, m, coins):
	if n == 0:
		return 1
	if n < 0:
		return 0
	if m < 0 and n >= 1:
		return 0
	c1 = count(n, m - 1, coins)
	c2 = count(n - coins[m - 1], m, coins)
	return c1 + c2


def count(n, m, coins):
	table = []
	for i in range(n):
		row = [0] * m
		table.append(row)
	for i in range(n):
		for j in range(m):
			if i == 0:
				table[i][j] = 1
			elif j == 0:
				table[i][j] = 0
			elif coins[j] >= i:
				table[i][j] = table[i][j - 1]
			else:
				table[i][j] = table[i - coins[j]][j] + table[i][j - 1]
	print table
	print(n, m)
	return table[n - 1][m]


def count_change(money, coins):
	if not coins:
		return 0
	if money < 1:
		return 0
	coins.sort()
	if money < coins[0]:
		return 0
	return count(money, len(coins), coins)


def test_unit():
	test.assert_equals(count_change(4, [1, 2]), 3)
	test.assert_equals(count_change(10, [5, 2, 3]), 4)
	test.assert_equals(count_change(11, [5, 7]), 0)

test_unit()
