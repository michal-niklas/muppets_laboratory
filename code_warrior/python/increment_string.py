DIGITS = '0123456789'


def split_last_digts(strng):
	n = len(strng)
	while n > 0:
		n -= 1
		if strng[n] not in DIGITS:
			return strng[:n + 1], strng[n + 1:]
	return strng


def increment_string(strng):
	if not strng:
		return '1'
	if not strng[-1] in '0123456789':
		return strng + '1'
	sa, sn = split_last_digts(strng)
	lsn = len(sn)
	sn2 = str(int(sn) + 1)
	while len(sn2) < lsn:
		sn2 = '0' + sn2
	return sa + sn2


import codewars_test as test


test.assert_equals(increment_string("foo"), "foo1")
test.assert_equals(increment_string("foobar001"), "foobar002")
test.assert_equals(increment_string("foobar1"), "foobar2")
test.assert_equals(increment_string("foobar00"), "foobar01")
test.assert_equals(increment_string("foobar99"), "foobar100")
test.assert_equals(increment_string("foobar099"), "foobar100")
test.assert_equals(increment_string(""), "1")


