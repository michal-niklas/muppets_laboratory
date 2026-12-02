# https://www.codewars.com/kata/55db7b239a11ac71d600009d/train/python
# https://en.wikipedia.org/wiki/Integer_triangle#Integer_triangles_with_a_120.C2.B0_angle

import Test as test

import math


def give_triang(per):
	tabs = []
	#stop = int(math.sqrt(per))
	stop = per / 3
	for n in range(1, stop):
		for m in range(n + 1, stop):
				a = m * m + m * n + n * n
				b = 2 * m * n + n * n
				c = m * m - n * n
				if a + b + c <= per:
					tab = [a, b, c]
					tab.sort()
					a, b, c = tab
					if tab not in tabs:
						while a + b + c <= per:
							tabs.append(tab)
							a += a
							b += b
							c += c
							tab = [a, b, c]
	tabs.sort()
	print('per=%d' % (per))
	print(tabs)
	return len(tabs)


test.describe("Basic Tests")
test.assert_equals(give_triang(5), 0)
test.assert_equals(give_triang(15), 1)
test.assert_equals(give_triang(30), 3)  # (3, 5, 7), (6, 10, 14) and (7, 8, 13)
test.assert_equals(give_triang(50), 5)
test.assert_equals(give_triang(80), 11)
test.assert_equals(give_triang(90), 13)
test.assert_equals(give_triang(150), 25)


"""
per=90
[[3, 5, 7], [5, 16, 19], [7, 8, 13], [7, 33, 37], [9, 15, 21], [11, 24, 31], [12, 20, 28], [14, 10, 6], [21, 24, 39], [26, 14, 16], [28, 20, 12], [38, 32, 10], [42, 18, 30]]
ok: [13]

per=90
[[3, 5, 7], [5, 16, 19], [6, 10, 14], [7, 8, 13], [7, 33, 37], [9, 15, 21], [10, 32, 38], [11, 24, 31], [12, 20, 28], [14, 16, 26], [18, 30, 42], [21, 24, 39]]

"""
