import Test as test

def str_count(strng, letter):
	return strng.count(letter)


test.assert_equals(str_count('hello', 'l'), 2)
test.assert_equals(str_count('hello', 'e'), 1)
test.assert_equals(str_count('codewars', 'c'), 1)
test.assert_equals(str_count('ggggg', 'g'), 5)
test.assert_equals(str_count('hello world', 'o'), 2)
