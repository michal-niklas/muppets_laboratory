def reduce_letters(s1, s2):
	l1 = ''
	for c in s1:
		if c in s2:
			l1 += c
	l2 = ''
	for c in s2:
		if c in s1:
			l2 += c
	return l1, l2


def lcs_inner(s1, s2):
	if s1 in s2:
		return s1
	longest = ''
	for i in range(len(s1)):
		s = ''
		for j in range(len(s2)):
			if s1[i] == s2[j]:
				s += s1[i]

def lcs(x, y):
	if y in x:
		return y
	if x in y:
		return y
	s1, s2 = reduce_letters(x, y)
	if not s1 or not s2:
		return ''
	if len(s1) > len(s2):
		s1, s2 = s2, s1
	if s1 in s2:
		return s1
	print(s1, s2)
	return lcs_inner(s1, s1)
		

import codewars_test as test

test.assert_equals(lcs("a", "b"), "")
test.assert_equals(lcs("a", "a"), "a")
test.assert_equals(lcs("abc", "ac"), "ac")
test.assert_equals(lcs("abcdef", "abc"), "abc")
test.assert_equals(lcs("abcdef", "acf"), "acf")        
test.assert_equals(lcs("anothertest", "notatest"), "nottest")
test.assert_equals(lcs("132535365", "123456789"), "12356")
test.assert_equals(lcs("finaltest", "zzzfinallyzzz"), "final")
