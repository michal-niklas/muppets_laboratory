def is_palindrome(s):
	if len(s) > 1:
		nl = len(s)
		for i in range(nl):
			if s[i] != s[nl - i - 1]:
				return False
	return True


def is_num_palindrome(n):
	ns = str(n)
	return is_palindrome(ns)


def reverse_num(n):
	ns = str(n)
	return int(ns[::-1])


def palindrome_chain_length(n):
	r = 0
	while True:
		if is_num_palindrome(n):
			return r
		r += 1
		n += reverse_num(n)


import codewars_test as test


@test.describe('Sample tests')
def sample_tests():
	@test.it('Palindromes')
	def palindromes_tests():
		test.assert_equals(palindrome_chain_length(1),  0)
		test.assert_equals(palindrome_chain_length(88), 0)
	@test.it('Non-palindromes')
	def non_palindromes_tests():
		test.assert_equals(palindrome_chain_length(87), 4)
		test.assert_equals(palindrome_chain_length(89), 24)
		test.assert_equals(palindrome_chain_length(10), 1)
