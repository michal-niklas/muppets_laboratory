import codewars_test as test


def is_palindrome(s):
	sl = len(s)
	m = int(sl / 2)
	for i in range(m):
		c1 = s[i]
		c2 = s[sl - i - 1]
		if c1.lower() != c2.lower():
			return False
	return True


@test.describe('sample tests')
def sample_tests():
	test.assert_equals(is_palindrome('a'), True)
	test.assert_equals(is_palindrome('aba'), True)
	test.assert_equals(is_palindrome('Abba'), True)
	test.assert_equals(is_palindrome('malam'), True)
	test.assert_equals(is_palindrome('walter'), False)
	test.assert_equals(is_palindrome('kodok'), True)
	test.assert_equals(is_palindrome('Kasue'), False)
