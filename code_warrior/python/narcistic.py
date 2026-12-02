import Test as test

def narcissistic(value):
	sn = str(value)
	sl = len(sn)
	s = 0
	for ds in sn:
		d = int(ds)
		s += d ** sl
	return value == s


test.assert_equals(narcissistic(7), True, '7 is narcissistic');
test.assert_equals(narcissistic(371), True, '371 is narcissistic');
test.assert_equals(narcissistic(122), False, '122 is not narcissistic')
test.assert_equals(narcissistic(4887), False, '4887 is not narcissistic')
