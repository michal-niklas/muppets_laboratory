from functools import lru_cache

@lru_cache(maxsize=None)
def break_chocolate(n, m):
	if n == 0:
		return 0
	if m == 0:
		return 0
	if n == 1:
		return m - 1
	if m == 1:
		return n - 1
	if n > m:
		n1, _ = divmod(n, 2)
		return 1 + break_chocolate(n1, m) + break_chocolate(n - n1, m)
	m1, _ = divmod(m, 2)
	return 1 + break_chocolate(n, m1) + break_chocolate(n, m - m1)

import codewars_test as test

@test.describe("Sample Tests")
def basic_tests():
	@test.it("Tests")
	def it_1():
		test.assert_equals(break_chocolate(2, 2), 3)
		test.assert_equals(break_chocolate(2, 3), 5)
		test.assert_equals(break_chocolate(5, 5), 24)
		test.assert_equals(break_chocolate(7, 4), 27)
		test.assert_equals(break_chocolate(1, 1), 0)
		test.assert_equals(break_chocolate(0, 0), 0)
		test.assert_equals(break_chocolate(6, 1), 5)
